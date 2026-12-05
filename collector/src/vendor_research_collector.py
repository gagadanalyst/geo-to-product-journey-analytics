#!/usr/bin/env python3
"""Collect public vendor documentation and prepare reviewable evidence candidates."""
from __future__ import annotations

import argparse
import csv
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from datetime import datetime, timezone
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from collector.src import vendor_page_probe as probe

REQUIRED_COLUMNS = {"vendor", "url"}
OPTIONAL_COLUMNS = {"capability_id", "search_terms", "source_type"}
MAX_PASSAGE_CHARS = 1200


class _VisibleTextParser(HTMLParser):
    SKIP_TAGS = {"script", "style", "noscript", "svg", "nav", "footer", "header"}
    BLOCK_TAGS = {"p", "li", "h1", "h2", "h3", "h4", "h5", "h6", "tr", "section", "article", "div"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip_depth = 0
        self.parts = []
        self.current = []

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        if tag in self.SKIP_TAGS:
            self.skip_depth += 1
        elif not self.skip_depth and tag in self.BLOCK_TAGS:
            self._flush()

    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag in self.SKIP_TAGS and self.skip_depth:
            self.skip_depth -= 1
        elif not self.skip_depth and tag in self.BLOCK_TAGS:
            self._flush()

    def handle_data(self, data):
        if not self.skip_depth and data.strip():
            self.current.append(data.strip())

    def _flush(self):
        text = re.sub(r"\s+", " ", " ".join(self.current)).strip()
        if text:
            self.parts.append(text)
        self.current = []


def extract_visible_passages(body: bytes, content_type: str | None) -> list[str]:
    if not content_type or "html" not in content_type.lower():
        return []
    parser = _VisibleTextParser()
    parser.feed(body.decode("utf-8", errors="replace"))
    parser._flush()
    passages = []
    for block in parser.parts:
        for chunk in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9])", block):
            passage = chunk.strip()
            if len(passage) >= 35:
                passages.append(passage[:MAX_PASSAGE_CHARS])
    return passages


def load_manifest(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fields = set(reader.fieldnames or [])
        missing = REQUIRED_COLUMNS - fields
        if missing:
            raise ValueError(f"manifest is missing required columns: {', '.join(sorted(missing))}")
        rows, seen = [], set()
        for line_number, raw in enumerate(reader, start=2):
            row = {key: (raw.get(key) or "").strip() for key in REQUIRED_COLUMNS | OPTIONAL_COLUMNS}
            if not row["vendor"] or not row["url"]:
                raise ValueError(f"manifest row {line_number} requires vendor and url")
            parsed = urlsplit(row["url"])
            if parsed.scheme != "https" or not parsed.netloc:
                raise ValueError(f"manifest row {line_number} must use an absolute HTTPS URL")
            key = (row["vendor"].casefold(), row["url"])
            if key in seen:
                raise ValueError(f"duplicate vendor/url in manifest row {line_number}")
            seen.add(key)
            rows.append(row)
    if not rows:
        raise ValueError("manifest contains no source rows")
    return rows


def build_candidates(source: dict, passages: list[str], captured_at: str) -> list[dict]:
    terms = [term.strip() for term in source.get("search_terms", "").split("|") if term.strip()]
    candidates = []
    for passage in passages:
        matched = [term for term in terms if term.casefold() in passage.casefold()]
        if terms and not matched:
            continue
        identity = "\n".join((source["vendor"], source["url"], source.get("capability_id", ""), passage))
        candidates.append({
            "evidence_candidate_id": hashlib.sha256(identity.encode("utf-8")).hexdigest()[:20],
            "vendor": source["vendor"],
            "capability_id": source.get("capability_id") or None,
            "source_url": source["url"],
            "source_type": source.get("source_type") or "vendor_documentation",
            "retrieved_at_utc": captured_at,
            "passage": passage,
            "matched_terms": matched,
            "review_status": "pending",
            "proposed_truth_status": None,
            "reviewer_notes": None,
            "extraction_method": "literal_search_term_match" if terms else "all_visible_passages",
        })
    return candidates


def run_collection(manifest: Path, output_dir: Path) -> dict:
    sources = load_manifest(manifest)
    output_dir.mkdir(parents=True, exist_ok=False)
    captures_dir = output_dir / "captures"
    captures_dir.mkdir()
    source_records, candidates, failures = [], [], 0

    for source in sources:
        captured_at = datetime.now(timezone.utc).isoformat()
        page_record = probe.capture_page(source["url"], captures_dir)
        page_record.update({
            "vendor": source["vendor"],
            "capability_id": source.get("capability_id") or None,
            "source_type": source.get("source_type") or "vendor_documentation",
        })
        body_path = captures_dir / f"{probe._slug(source['url'])}.body"
        passages = []
        if page_record.get("outcome") == "success" and body_path.exists():
            passages = extract_visible_passages(body_path.read_bytes(), page_record.get("content_type"))
            candidates.extend(build_candidates(source, passages, captured_at))
        else:
            failures += 1
        page_record["visible_passage_count"] = len(passages)
        source_records.append(page_record)

    (output_dir / "source_records.json").write_text(json.dumps(source_records, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    with (output_dir / "evidence_candidates.jsonl").open("w", encoding="utf-8") as handle:
        for candidate in candidates:
            handle.write(json.dumps(candidate, ensure_ascii=False) + "\n")
    review_fields = ["evidence_candidate_id", "vendor", "capability_id", "source_url", "source_type",
                     "retrieved_at_utc", "passage", "matched_terms", "review_status",
                     "proposed_truth_status", "reviewer_notes", "extraction_method"]
    with (output_dir / "evidence_review.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=review_fields)
        writer.writeheader()
        for candidate in candidates:
            row = dict(candidate)
            row["matched_terms"] = " | ".join(row["matched_terms"])
            writer.writerow(row)
    summary = {
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "manifest": str(manifest),
        "source_count": len(sources),
        "successful_sources": len(sources) - failures,
        "failed_or_skipped_sources": failures,
        "candidate_count": len(candidates),
        "truth_dataset_modified": False,
        "review_required_before_truth_update": True,
    }
    (output_dir / "run_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    try:
        summary = run_collection(args.manifest, args.output_dir)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    return 1 if summary["failed_or_skipped_sources"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
