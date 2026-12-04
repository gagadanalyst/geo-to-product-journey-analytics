import hashlib
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import vendor_page_probe as probe


class VendorPageProbeTests(unittest.TestCase):
    def test_extracts_html_title(self):
        self.assertEqual(probe.extract_title(b"<html><title>Vendor &amp; Product</title></html>", "text/html; charset=utf-8"), "Vendor & Product")
        self.assertIsNone(probe.extract_title(b"<title>No</title>", "application/json"))

    def test_content_hash_is_sha256(self):
        body = b"sample response"
        self.assertEqual(probe.content_hash(body), hashlib.sha256(body).hexdigest())

    def test_rejects_response_over_maximum(self):
        class Response:
            def read(self, size):
                return b"x" * size

        with self.assertRaisesRegex(ValueError, "exceeds maximum size"):
            probe.read_limited(Response(), 4)

    def test_robots_disallow_prevents_page_request(self):
        with patch.object(probe, "robots_allowed", return_value=(False, "robots.txt disallows retrieval")):
            record = probe.capture_page("https://vendor.example/page", Path("."))
        self.assertTrue(record["outcome"].startswith("skipped"))
        self.assertIsNone(record["http_status"])


if __name__ == "__main__":
    unittest.main()
