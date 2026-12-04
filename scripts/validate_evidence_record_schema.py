#!/usr/bin/env python3
"""Validate the evidence schema and examples embedded in their Markdown source."""

from __future__ import annotations

import ipaddress
import json
import re
import sys
from datetime import date, datetime
from pathlib import Path
from urllib.parse import urlsplit

from jsonschema import Draft202012Validator, FormatChecker
from jsonschema.exceptions import SchemaError


DOCUMENT = Path(__file__).resolve().parents[1] / "docs/research/EVIDENCE_RECORD_SCHEMA.md"
EXPECTED_RECORD_COUNT = 8


def _section_markdown(markdown: str, heading: str) -> str:
    matches = list(re.finditer(rf"(?m)^## {re.escape(heading)}\s*$", markdown))
    if not matches:
        raise ValueError(f'missing expected section "{heading}"')
    if len(matches) != 1:
        raise ValueError(f'expected exactly one section "{heading}"; found {len(matches)}')
    start = matches[0].end()
    next_heading = re.search(r"(?m)^## ", markdown[start:])
    end = start + next_heading.start() if next_heading else len(markdown)
    return markdown[start:end]


def _single_json_block(section: str, description: str) -> object:
    blocks = re.findall(r"(?ms)^```json\s*\n(.*?)^```\s*$", section)
    if len(blocks) != 1:
        raise ValueError(f"expected exactly one JSON code block in {description}; found {len(blocks)}")
    try:
        return json.loads(blocks[0])
    except json.JSONDecodeError as exc:
        raise ValueError(f"invalid JSON in {description}: {exc}") from exc


def load_document(markdown: str) -> tuple[dict, list[dict]]:
    schema = _single_json_block(_section_markdown(markdown, "Proposed JSON Schema"), '"Proposed JSON Schema"')
    records = _single_json_block(_section_markdown(markdown, "Example records"), '"Example records"')
    if not isinstance(schema, dict):
        raise ValueError('the JSON block in "Proposed JSON Schema" must be an object')
    if not isinstance(records, list):
        raise ValueError('the JSON block in "Example records" must be an array')
    if len(records) != EXPECTED_RECORD_COUNT:
        raise ValueError(f"expected {EXPECTED_RECORD_COUNT} example records; found {len(records)}")
    return schema, records


def _absolute_http_uri(value: object) -> bool:
    if not isinstance(value, str):
        return False
    try:
        parsed = urlsplit(value)
        if parsed.scheme not in {"http", "https"} or not parsed.netloc or any(c.isspace() for c in value):
            return False
        if parsed.netloc.endswith(":"):
            return False
        hostname = parsed.hostname
        if not hostname:
            return False
        # Accessing .port performs urllib's syntax and range validation.
        parsed.port
        try:
            ipaddress.ip_address(hostname)
            return True
        except ValueError:
            ascii_hostname = hostname.encode("idna").decode("ascii")
            normalized = ascii_hostname[:-1] if ascii_hostname.endswith(".") else ascii_hostname
            if not normalized or len(normalized) > 253:
                return False
            labels = normalized.split(".")
            return all(
                len(label) <= 63
                and re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?", label)
                for label in labels
            )
    except ValueError:
        return False


def _timezone_datetime(value: object) -> bool:
    if not isinstance(value, str) or not re.fullmatch(
        r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(?::\d{2}(?:\.\d+)?)?(?:Z|[+-]\d{2}:\d{2})", value
    ):
        return False
    try:
        datetime.fromisoformat(value[:-1] + "+00:00" if value.endswith("Z") else value)
        return True
    except ValueError:
        return False


def make_format_checker() -> FormatChecker:
    checker = FormatChecker()

    @checker.checks("http-uri")
    def check_http_uri(value: object) -> bool:
        return _absolute_http_uri(value)

    @checker.checks("timezone-date-time")
    def check_timezone_datetime(value: object) -> bool:
        return _timezone_datetime(value)

    @checker.checks("date")
    def check_date(value: object) -> bool:
        if not isinstance(value, str):
            return False
        try:
            date.fromisoformat(value)
            return bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", value))
        except ValueError:
            return False

    return checker


def _cross_field_errors(record: dict, record_label: str) -> list[str]:
    errors: list[str] = []
    evidence = record.get("evidence")
    if not isinstance(evidence, dict):
        return errors  # JSON Schema will report the malformed parent.
    references = evidence.get("references", [])
    if not isinstance(references, list):
        errors.append(f"{record_label}: evidence.references must be an array")
        return errors
    cited_indexes = set()
    for position, reference in enumerate(references):
        index = reference.get("block_index") if isinstance(reference, dict) else None
        if isinstance(index, bool) or not isinstance(index, int) or index < 0:
            errors.append(f"{record_label}: evidence.references[{position}].block_index must be a non-negative integer")
        else:
            cited_indexes.add(index)

    interpretation = record.get("interpretation")
    if not isinstance(interpretation, dict):
        return errors
    scoped_values: list[tuple[str, object]] = []
    if "product_scope" in interpretation:
        scoped_values.append(("interpretation.product_scope.source_reference_indexes", interpretation["product_scope"]))
    for field in ("access_conditions", "dependencies"):
        values = interpretation.get(field, [])
        if isinstance(values, list):
            scoped_values.extend((f"interpretation.{field}[{i}].source_reference_indexes", item) for i, item in enumerate(values))

    for field, item in scoped_values:
        if not isinstance(item, dict):
            continue
        indexes = item.get("source_reference_indexes")
        if not isinstance(indexes, list):
            errors.append(f"{record_label}: {field} must be an array of non-negative integer indexes")
            continue
        for position, index in enumerate(indexes):
            if isinstance(index, bool) or not isinstance(index, int) or index < 0:
                errors.append(f"{record_label}: {field}[{position}] must be a non-negative integer block index")
            elif index not in cited_indexes:
                errors.append(f"{record_label}: {field} contains block index {index} absent from evidence.references")
    return errors


def validate(markdown: str) -> list[str]:
    schema, records = load_document(markdown)
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=make_format_checker())
    errors: list[str] = []
    for position, record in enumerate(records, start=1):
        record_id = record.get("record_id") if isinstance(record, dict) else None
        label = f"example {position} ({record_id or 'record_id missing'})"
        for error in sorted(validator.iter_errors(record), key=lambda item: list(map(str, item.absolute_path))):
            field = ".".join(str(part) for part in error.absolute_path) or "<record>"
            errors.append(f"{label}: {field}: {error.message}")
        if isinstance(record, dict):
            errors.extend(_cross_field_errors(record, label))
    return errors


def main() -> int:
    try:
        errors = validate(DOCUMENT.read_text(encoding="utf-8"))
    except (OSError, ValueError, SchemaError) as exc:
        print(f"Validation setup failed: {exc}", file=sys.stderr)
        return 2
    if errors:
        print(f"Evidence record validation failed with {len(errors)} error(s):", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print(f"Validated {EXPECTED_RECORD_COUNT} evidence example records against Draft 2020-12.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
