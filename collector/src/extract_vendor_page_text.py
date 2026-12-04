#!/usr/bin/env python3
"""Extract readable structural text blocks from previously captured HTML."""

from __future__ import annotations

from datetime import datetime, timezone
from html.parser import HTMLParser
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit


DEFAULT_CAPTURE_DIR = Path.home() / ".local/share/geo-product-source-pilot/run-20261203T172350.371099Z"
OUTPUT_ROOT = Path.home() / ".local/share/geo-product-source-pilot"
EXCLUDED_TAGS = {"script", "style", "noscript", "svg", "nav", "footer"}
BLOCK_TAGS = {
    **{f"h{level}": f"heading_h{level}" for level in range(1, 7)},
    "p": "paragraph",
    "li": "list_item",
    "td": "table_cell",
    "th": "table_header",
}
VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
CHROME_MARKERS = {"topbar", "navbar", "navigation", "breadcrumb", "sidebar", "footer"}
PAGE_CONTROL_LABELS = {"copy page", "helpful", "could be better"}
PLAN_GROUPS = {"free": "card1", "growth": "card2", "enterprise": "card3"}


def _slug(url: str) -> str:
    parsed = urlsplit(url)
    return parsed.netloc.replace(".", "_") + "_" + (parsed.path.strip("/").replace("/", "_") or "root")


def source_id(url: str) -> str:
    """Return a readable URL slug with a deterministic collision-resistant suffix."""
    digest = hashlib.sha256(url.encode("utf-8")).hexdigest()[:12]
    return f"{_slug(url)}-{digest}"


def normalize_whitespace(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def _path_entry(tag: str, attrs: dict[str, str | None]) -> str:
    parts = [tag]
    if attrs.get("id"):
        parts.append(f"#{attrs['id']}")
    if attrs.get("data-framer-name"):
        parts.append(f"[{attrs['data-framer-name']}]")
    elif attrs.get("class"):
        classes = " ".join(attrs["class"].split()[:2])
        parts.append(f".{classes}")
    return "".join(parts)


class _BlockParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[dict] = []
        self.active: list[dict] = []
        self.blocks: list[tuple[int, dict]] = []
        self.sequence = 0
        self.has_main = False
        self.has_article = False

    @property
    def hidden(self) -> bool:
        return any(node["hidden"] for node in self.stack)

    def _scope(self) -> str:
        tags = [node["tag"] for node in self.stack]
        if "article" in tags:
            return "article"
        if any(node["tag"] == "main" or node["attrs"].get("role") == "main" or node["attrs"].get("id") == "main" for node in self.stack):
            return "main"
        if "body" in tags:
            return "body"
        return "document"

    def _context(self) -> tuple[list[str], str | None, str | None]:
        ancestors = self.stack[:-1]
        path = [_path_entry(node["tag"], node["attrs"]) for node in ancestors[-8:]]
        group = None
        for node in reversed(ancestors):
            name = node["attrs"].get("data-framer-name")
            if name and re.fullmatch(r"card(?:\s*\d+)?", name.strip(), flags=re.I):
                group = name.strip()
                break
        if group is None:
            names = [
                (node["attrs"].get("data-framer-name") or "").strip().casefold()
                for node in ancestors
            ]
            plan_names = set(names).intersection(PLAN_GROUPS)
            if len(plan_names) == 1 and "mxp & competitor stack" in names:
                group = PLAN_GROUPS[plan_names.pop()]

        responsive = None
        for node in reversed(ancestors):
            name = (node["attrs"].get("data-framer-name") or "").strip().casefold()
            match = re.search(r"(?:^|[-\s])(desktop|mobile|tablet|phone)(?:$|[-\s])", name)
            if match:
                responsive = match.group(1)
                break
        return path, group, responsive

    def _start_block(self, tag: str, block_type: str, attrs: dict[str, str | None], responsive: bool = False) -> None:
        path, group, responsive_context = self._context()
        block = {
            "block_type": block_type,
            "text": "",
            "semantic_scope": self._scope(),
            "ancestor_path": path,
        }
        if group:
            block["group_id"] = group
        if responsive_context:
            block["responsive_context"] = responsive_context
        if tag in {"a", "button"}:
            if tag == "a" and attrs.get("href"):
                block["href"] = attrs["href"]
        self.active.append({"tag": tag, "block": block, "sequence": self.sequence, "responsive": responsive})
        self.sequence += 1

    def handle_starttag(self, tag: str, attrs) -> None:
        tag = tag.lower()
        attr_map = {key.lower(): value for key, value in attrs}
        class_tokens = set((attr_map.get("class") or "").lower().split())
        framer_name = (attr_map.get("data-framer-name") or "").lower()
        chrome = bool(class_tokens.intersection(CHROME_MARKERS)) or framer_name in {"header", "footer", "navigation", "breadcrumbs"}
        hidden = self.hidden or tag in EXCLUDED_TAGS or chrome
        if tag == "main" or attr_map.get("role") == "main" or attr_map.get("id") == "main":
            self.has_main = True
        if tag == "article":
            self.has_article = True
        if tag not in VOID_TAGS:
            self.stack.append({"tag": tag, "attrs": attr_map, "hidden": hidden})
        if hidden:
            return

        parent_tags = {node["tag"] for node in self.stack[:-1]}
        nested_in_control = any(item["tag"] in {"a", "button"} for item in self.active)
        if tag in BLOCK_TAGS and not nested_in_control and not (tag == "p" and parent_tags.intersection({"li", "td", "th"})):
            responsive = tag == "h1" and any("ssr-variant" in (node["attrs"].get("class") or "").split() for node in self.stack[:-1])
            self._start_block(tag, BLOCK_TAGS[tag], attr_map, responsive)
        elif tag in {"a", "button"}:
            inside_content_scope = self._scope() in {"article", "main"}
            inside_block = any(item["tag"] in BLOCK_TAGS for item in self.active)
            meaningful_anchor = tag == "a" and bool(attr_map.get("href"))
            if inside_content_scope and not inside_block and (meaningful_anchor or tag == "button"):
                self._start_block(tag, "link" if tag == "a" else "button", attr_map)

    def handle_startendtag(self, tag: str, attrs) -> None:
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        found = None
        for index in range(len(self.stack) - 1, -1, -1):
            if self.stack[index]["tag"] == tag:
                found = index
                break
        if found is None:
            return
        popped = {node["tag"] for node in self.stack[found:]}
        del self.stack[found:]
        for item in list(self.active):
            if item["tag"] in popped:
                self._finish(item)

    def _finish(self, item: dict) -> None:
        text = normalize_whitespace(item["block"]["text"])
        if text:
            self.blocks.append((item["sequence"], {**item["block"], "text": text, "_responsive_variant": item["responsive"]}))
        self.active.remove(item)

    def handle_data(self, data: str) -> None:
        if not self.hidden:
            for item in self.active:
                item["block"]["text"] += data

    def result(self) -> list[dict]:
        for item in list(self.active):
            self._finish(item)

        completed = sorted(self.blocks, key=lambda pair: pair[0])
        # Responsive H1 copies are marked in source markup. Collapse only those
        # copies, retaining same-text headings elsewhere in the document.
        responsive_headings: set[str] = set()
        result = []
        for _, block in completed:
            scope = block["semantic_scope"]
            if self.has_article and scope != "article":
                continue
            if not self.has_article and self.has_main and scope != "main":
                continue
            is_variant = block.pop("_responsive_variant")
            if block["block_type"] == "button" and block["text"].casefold() in PAGE_CONTROL_LABELS:
                continue
            if is_variant:
                key = block["text"]
                if key in responsive_headings:
                    continue
                responsive_headings.add(key)
            result.append(block)
        return result


def extract_blocks(html: bytes, content_type: str | None = None) -> list[dict]:
    charset = "utf-8"
    if content_type:
        for part in content_type.split(";")[1:]:
            key, sep, value = part.strip().partition("=")
            if sep and key.lower() == "charset":
                charset = value.strip(' "\'') or charset
                break
    try:
        source = html.decode(charset, errors="replace")
    except LookupError:
        source = html.decode("utf-8", errors="replace")
    parser = _BlockParser()
    parser.feed(source)
    parser.close()
    return parser.result()


def load_sources(capture_dir: Path) -> list[dict]:
    metadata_files = sorted(capture_dir.glob("*.json"))
    body_files = sorted(capture_dir.glob("*.body"))
    metadata_by_slug: dict[str, tuple[Path, dict]] = {}
    for metadata_path in metadata_files:
        metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        slug = _slug(metadata["requested_url"])
        if slug in metadata_by_slug:
            raise ValueError(f"duplicate metadata for source {slug}")
        metadata_by_slug[slug] = (metadata_path, metadata)

    body_by_slug = {path.stem: path for path in body_files}
    if len(body_by_slug) != len(body_files):
        raise ValueError("duplicate body filenames")
    if set(body_by_slug) != set(metadata_by_slug):
        missing_body = sorted(set(metadata_by_slug) - set(body_by_slug))
        missing_metadata = sorted(set(body_by_slug) - set(metadata_by_slug))
        raise ValueError(f"body/metadata mismatch; missing bodies={missing_body}, missing metadata={missing_metadata}")

    sources = []
    for slug, body_path in sorted(body_by_slug.items()):
        metadata = metadata_by_slug[slug][1]
        body = body_path.read_bytes()
        blocks = extract_blocks(body, metadata.get("content_type"))
        sources.append({
            "vendor_source_id": source_id(metadata["requested_url"]),
            "requested_url": metadata["requested_url"],
            "final_url": metadata.get("final_url"),
            "page_title": metadata.get("page_title"),
            "original_collection_timestamp_utc": metadata.get("collection_timestamp_utc"),
            "original_html_sha256": metadata.get("sha256"),
            "extraction_timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "text_blocks": blocks,
            "total_block_count": len(blocks),
            "total_extracted_character_count": sum(len(block["text"]) for block in blocks),
        })
    return sources


def new_output_path() -> Path:
    OUTPUT_ROOT.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
    run_dir = OUTPUT_ROOT / f"extraction-run-{stamp}"
    suffix = 1
    while run_dir.exists():
        run_dir = OUTPUT_ROOT / f"extraction-run-{stamp}-{suffix}"
        suffix += 1
    run_dir.mkdir()
    return run_dir / "vendor_page_text.jsonl"


def main() -> int:
    capture_dir = Path(sys.argv[1]).expanduser() if len(sys.argv) > 1 else DEFAULT_CAPTURE_DIR
    sources = load_sources(capture_dir)
    output_path = new_output_path()
    with output_path.open("w", encoding="utf-8") as output:
        for source in sources:
            output.write(json.dumps(source, ensure_ascii=False) + "\n")
    print(f"Extracted {len(sources)} source pages to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
