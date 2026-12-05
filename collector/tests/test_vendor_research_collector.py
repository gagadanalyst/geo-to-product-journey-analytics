import csv
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import vendor_research_collector as research


class VendorResearchCollectorTests(unittest.TestCase):
    def test_extracts_visible_passages_and_skips_navigation(self):
        html = b"<html><nav>Navigation text that should not be present.</nav><main><p>Product teams can build event funnels and retention reports.</p><script>secret hidden text</script></main></html>"
        passages = research.extract_visible_passages(html, "text/html; charset=utf-8")
        self.assertTrue(any("event funnels" in item for item in passages))
        self.assertFalse(any("Navigation" in item or "secret" in item for item in passages))

    def test_manifest_requires_https(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "sources.csv"
            path.write_text("vendor,url\nPostHog,http://posthog.com/docs\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "HTTPS"):
                research.load_manifest(path)

    def test_manifest_rejects_duplicate_sources(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "sources.csv"
            path.write_text("vendor,url\nPostHog,https://posthog.com/docs\nPostHog,https://posthog.com/docs\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duplicate"):
                research.load_manifest(path)

    def test_candidates_remain_pending_without_truth_status(self):
        source = {"vendor": "PostHog", "url": "https://posthog.com/docs", "capability_id": "funnels", "search_terms": "funnel|conversion"}
        rows = research.build_candidates(source, ["Teams can build event funnels to understand conversion."], "2026-12-05T00:00:00+00:00")
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["review_status"], "pending")
        self.assertIsNone(rows[0]["proposed_truth_status"])

    def test_run_emits_review_queue_and_does_not_change_truth_data(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            manifest = root / "sources.csv"
            manifest.write_text("vendor,url,capability_id,search_terms\nPostHog,https://posthog.com/docs,funnels,funnel\n", encoding="utf-8")
            output = root / "run"
            fake_record = {"requested_url": "https://posthog.com/docs", "outcome": "success", "content_type": "text/html", "http_status": 200}
            def capture(url, directory):
                (directory / "posthog_com_docs.body").write_bytes(b"<p>Teams can build event funnels to understand conversion.</p>")
                return fake_record
            with patch.object(research.probe, "capture_page", side_effect=capture):
                with patch.object(research.probe, "_slug", return_value="posthog_com_docs"):
                    summary = research.run_collection(manifest, output)
            self.assertEqual(summary["candidate_count"], 1)
            self.assertFalse(summary["truth_dataset_modified"])
            with (output / "evidence_review.csv").open(encoding="utf-8") as handle:
                row = next(csv.DictReader(handle))
            self.assertEqual(row["review_status"], "pending")
            self.assertEqual(row["proposed_truth_status"], "")


if __name__ == "__main__":
    unittest.main()
