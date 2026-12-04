import json
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import validate_evidence_record_schema as validate_records


DOCUMENT = validate_records.DOCUMENT


class EvidenceRecordValidationTests(unittest.TestCase):
    def setUp(self):
        self.markdown = DOCUMENT.read_text(encoding="utf-8")
        self.schema, self.records = validate_records.load_document(self.markdown)

    def test_embedded_eight_examples_validate(self):
        self.assertEqual(validate_records.validate(self.markdown), [])

    def test_rejects_missing_or_mismatched_block_reference(self):
        record = json.loads(json.dumps(self.records[0]))
        record["interpretation"]["product_scope"]["source_reference_indexes"] = [999]
        errors = validate_records._cross_field_errors(record, "example 1")
        self.assertTrue(any("block index 999" in error for error in errors))

    def test_boolean_block_indexes_are_malformed(self):
        record = json.loads(json.dumps(self.records[0]))
        record["evidence"]["references"][0]["block_index"] = True
        record["interpretation"]["product_scope"]["source_reference_indexes"] = [True]
        errors = validate_records._cross_field_errors(record, "example 1")
        self.assertTrue(any("evidence.references[0].block_index" in error for error in errors))
        self.assertTrue(any("source_reference_indexes[0]" in error for error in errors))

    def test_schema_rejects_wrong_capability_category_pair(self):
        record = json.loads(json.dumps(self.records[0]))
        record["interpretation"]["capability_mapping"]["category_id"] = "engagement"
        from jsonschema import Draft202012Validator

        errors = list(Draft202012Validator(self.schema, format_checker=validate_records.make_format_checker()).iter_errors(record))
        self.assertTrue(any("capability_mapping" in ".".join(map(str, error.absolute_path)) for error in errors))

    def test_timezone_datetime_accepts_iso_values_with_or_without_seconds(self):
        checker = validate_records.make_format_checker()
        self.assertTrue(checker.conforms("2026-12-03T17:23Z", "timezone-date-time"))
        self.assertTrue(checker.conforms("2026-12-03T17:23:50+00:00", "timezone-date-time"))
        self.assertTrue(checker.conforms("2026-12-03T17:23:50.125-05:00", "timezone-date-time"))

    def test_timezone_datetime_rejects_missing_timezone_and_invalid_calendar_or_time(self):
        checker = validate_records.make_format_checker()
        self.assertFalse(checker.conforms("2026-12-03T17:23:50", "timezone-date-time"))
        self.assertFalse(checker.conforms("2026-02-30T17:23Z", "timezone-date-time"))
        self.assertFalse(checker.conforms("2026-12-03T25:00Z", "timezone-date-time"))

    def test_http_uri_requires_http_scheme_valid_hostname_and_port(self):
        checker = validate_records.make_format_checker()
        for value in (
            "http://example.com",
            "https://example.com/path?q=1",
            "https://127.0.0.1:8443/",
            "http://example.com:80/",
            "https://example.com:443/path",
        ):
            with self.subTest(value=value):
                self.assertTrue(checker.conforms(value, "http-uri"))
        for value in (
            "/relative/path",
            "ftp://example.com/file",
            "https:///missing-host",
            "https://bad_host.example/",
            "https://-bad.example/",
            "https://example.com:",
            "https://example.com:/path",
            "https://example.com:invalid/",
            "https://example.com:65536/",
        ):
            with self.subTest(value=value):
                self.assertFalse(checker.conforms(value, "http-uri"))

    def test_rejects_missing_duplicate_or_malformed_markdown_sections_and_blocks(self):
        with self.assertRaisesRegex(ValueError, 'missing expected section "Example records"'):
            validate_records.load_document(self.markdown.replace("## Example records", "## Examples"))

        duplicate_section = self.markdown + "\n## Example records\n"
        with self.assertRaisesRegex(ValueError, 'exactly one section "Example records"'):
            validate_records.load_document(duplicate_section)

        duplicate_block = self.markdown.replace(
            "```\n\n## Field definitions", "```\n\n```json\n{}\n```\n\n## Field definitions", 1
        )
        with self.assertRaisesRegex(ValueError, "found 2"):
            validate_records.load_document(duplicate_block)

        malformed_block = self.markdown.replace("\n```\n\n## Field definitions", "\n\n## Field definitions", 1)
        with self.assertRaisesRegex(ValueError, "expected exactly one JSON code block"):
            validate_records.load_document(malformed_block)

    def test_rejects_incorrect_example_record_count(self):
        records = list(self.records[:-1])
        section = validate_records._section_markdown(self.markdown, "Example records")
        original_block = re.search(r"(?ms)^```json\s*\n(.*?)^```\s*$", section).group(0)
        replacement = "```json\n" + json.dumps(records, indent=2) + "\n```\n"
        modified = self.markdown.replace(original_block, replacement, 1)
        with self.assertRaisesRegex(ValueError, "expected 8 example records; found 7"):
            validate_records.load_document(modified)


if __name__ == "__main__":
    unittest.main()
