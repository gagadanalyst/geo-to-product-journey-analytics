#!/usr/bin/env python3
"""Capture a small set of public vendor pages using ordinary HTTP."""

from __future__ import annotations

import hashlib
from html.parser import HTMLParser
import json
from datetime import datetime, timezone
from pathlib import Path
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from urllib.robotparser import RobotFileParser


PAGES = (
    "https://posthog.com/docs/product-analytics",
    "https://www.amplitude.com/docs/analytics/product-analytics",
    "https://mixpanel.com/pricing/",
    "https://support.pendo.io/hc/en-us/articles/20826000368411-Take-a-tour-of-Pendo",
)
USER_AGENT = "GeoProductSourcePilotProbe/0.1 (+https://example.org/contact)"
TIMEOUT_SECONDS = 15
MAX_RESPONSE_BYTES = 5 * 1024 * 1024
OUTPUT_ROOT = Path.home() / ".local/share/geo-product-source-pilot"


class _TitleParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.in_title = False
        self.parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() == "title":
            self.in_title = True

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "title":
            self.in_title = False

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.parts.append(data)


def extract_title(body: bytes, content_type: str | None) -> str | None:
    """Extract a title from HTML without modifying the stored response bytes."""
    if not content_type or "html" not in content_type.lower():
        return None
    charset = "utf-8"
    for item in content_type.split(";")[1:]:
        key, sep, value = item.strip().partition("=")
        if sep and key.lower() == "charset":
            charset = value.strip(' "\'') or charset
            break
    try:
        text = body.decode(charset, errors="replace")
    except LookupError:
        text = body.decode("utf-8", errors="replace")
    parser = _TitleParser()
    try:
        parser.feed(text)
    except Exception:
        return None
    title = "".join(parser.parts).strip()
    return title or None


def content_hash(body: bytes) -> str:
    return hashlib.sha256(body).hexdigest()


def read_limited(response, max_bytes: int = MAX_RESPONSE_BYTES) -> bytes:
    body = response.read(max_bytes + 1)
    if len(body) > max_bytes:
        raise ValueError(f"response exceeds maximum size of {max_bytes} bytes")
    return body


def robots_allowed(url: str) -> tuple[bool, str]:
    parsed = urlsplit(url)
    robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"
    request = Request(robots_url, headers={"User-Agent": USER_AGENT})
    try:
        with urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            status = response.getcode()
            if status < 200 or status >= 300:
                return False, f"robots.txt returned HTTP {status}"
            text = response.read(MAX_RESPONSE_BYTES + 1).decode("utf-8", errors="replace")
            if len(text.encode("utf-8")) > MAX_RESPONSE_BYTES:
                return False, "robots.txt exceeds maximum size"
    except (HTTPError, URLError, TimeoutError, OSError) as exc:
        return False, f"could not retrieve robots.txt: {exc}"
    parser = RobotFileParser(robots_url)
    parser.parse(text.splitlines())
    return parser.can_fetch(USER_AGENT, url), "robots.txt disallows retrieval"


def _new_run_dir() -> Path:
    OUTPUT_ROOT.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
    candidate = OUTPUT_ROOT / f"run-{stamp}"
    suffix = 1
    while candidate.exists():
        candidate = OUTPUT_ROOT / f"run-{stamp}-{suffix}"
        suffix += 1
    candidate.mkdir()
    return candidate


def _slug(url: str) -> str:
    parsed = urlsplit(url)
    return parsed.netloc.replace(".", "_") + "_" + (parsed.path.strip("/").replace("/", "_") or "root")


def capture_page(url: str, run_dir: Path) -> dict:
    record = {
        "requested_url": url,
        "final_url": None,
        "page_title": None,
        "collection_timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "http_status": None,
        "content_type": None,
        "response_byte_count": None,
        "sha256": None,
        "collection_method": "Python urllib ordinary HTTP GET",
        "outcome": None,
    }
    allowed, reason = robots_allowed(url)
    if not allowed:
        record["outcome"] = f"skipped: {reason}"
        return record

    request = Request(url, headers={"User-Agent": USER_AGENT}, method="GET")
    try:
        with urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            body = read_limited(response)
            record.update(
                final_url=response.geturl(),
                http_status=response.getcode(),
                content_type=response.headers.get("Content-Type"),
                response_byte_count=len(body),
                sha256=content_hash(body),
                page_title=extract_title(body, response.headers.get("Content-Type")),
                outcome="success",
            )
            (run_dir / f"{_slug(url)}.body").write_bytes(body)
    except HTTPError as exc:
        record.update(final_url=exc.geturl(), http_status=exc.code, content_type=exc.headers.get("Content-Type"), outcome=f"failure: HTTP {exc.code}")
    except (URLError, TimeoutError, OSError, ValueError) as exc:
        record["outcome"] = f"failure: {exc}"
    return record


def main() -> int:
    run_dir = _new_run_dir()
    had_failure = False
    for index, url in enumerate(PAGES, start=1):
        record = capture_page(url, run_dir)
        (run_dir / f"{index:02d}-{_slug(url)}.json").write_text(
            json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        outcome = record["outcome"] or "failure: unknown"
        print(f"{outcome.split(':', 1)[0]}: {url} ({outcome})")
        had_failure |= outcome.startswith("failure")
    print(f"Run data: {run_dir}")
    return 1 if had_failure else 0


if __name__ == "__main__":
    sys.exit(main())
