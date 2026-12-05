"""Tests for deterministic GEO response extraction and DuckDB persistence."""
import tempfile
import unittest
from pathlib import Path

import duckdb

from data_pipeline.src.process_geo_results import extract_record, persist, response_key


class GeoExtractionTests(unittest.TestCase):
    def setUp(self):
        self.truth = {
            ("posthog", "session_replay"): {
                "status": "Full", "assessment_date": "2026-12-04",
                "evidence_record_ids": ["ev-posthog-session-replay-001"],
                "source_urls": ["https://posthog.com/docs/session-replay"],
            },
            ("mixpanel", "feature_flags"): {
                "status": "Unknown", "assessment_date": "2026-12-04",
                "evidence_record_ids": ["ev-mixpanel-feature-flags-001"],
                "source_urls": ["https://mixpanel.com/pricing/"],
            },
        }

    def test_extracts_brand_urls_and_status_candidates_without_collapsing_unknown(self):
        record = {
            "cycle_id": "cycle-a", "repetition": 1, "prompt_id": "P003",
            "provider": "groq", "model": "test-model", "experiment_mode": "baseline_no_search",
            "response_text": (
                "PostHog supports Full session replay (https://posthog.com/docs/session-replay).\n"
                "Mixpanel feature flags are Unknown, not None."
            ),
        }
        result = extract_record(record, self.truth)
        self.assertEqual(result["mentions"][0]["vendor_id"], "posthog")
        self.assertEqual(result["mentions"][0]["mention_count"], 1)
        self.assertEqual(len(result["urls"]), 1)
        self.assertEqual(result["urls"][0]["source_domain"], "posthog.com")
        by_vendor = {(c["vendor_id"], c["capability_id"]): c for c in result["claims"]}
        self.assertEqual(by_vendor[("posthog", "session_replay")]["status_comparison"], "match")
        self.assertIsNone(by_vendor[("mixpanel", "feature_flags")]["stated_status"])
        self.assertEqual(by_vendor[("mixpanel", "feature_flags")]["truth_status"], "Unknown")
        self.assertEqual(by_vendor[("mixpanel", "feature_flags")]["status_comparison"], "not_comparable")

    def test_unknown_and_none_are_distinct_status_values(self):
        record = {
            "cycle_id": "cycle-b", "repetition": 1, "prompt_id": "P008",
            "provider": "groq", "model": "test-model", "experiment_mode": "baseline_no_search",
            "response_text": "Mixpanel feature flags: None.",
        }
        result = extract_record(record, self.truth)
        claim = next(c for c in result["claims"] if c["vendor_id"] == "mixpanel")
        self.assertEqual(claim["truth_status"], "Unknown")
        self.assertEqual(claim["stated_status"], "None")
        self.assertEqual(claim["status_comparison"], "mismatch")

    def test_response_key_is_stable(self):
        record = {"cycle_id": "c", "repetition": 1, "prompt_id": "P001", "provider": "groq", "model": "m", "experiment_mode": "baseline_no_search"}
        self.assertEqual(response_key(record), response_key(record.copy()))


class GeoDuckDBTests(unittest.TestCase):
    def test_persistence_views_denominator_and_idempotency(self):
        records = [
            {"cycle_id": "c", "repetition": 1, "prompt_id": "P003", "prompt_category": "feature_knowledge", "provider": "groq", "model": "m", "experiment_mode": "baseline_no_search", "brand_cues": "named", "status": "success", "response_text": "PostHog session replay is Full.", "search_results": [{"title": "Docs", "url": "https://posthog.com/docs", "content": "Snippet", "score": 0.9, "published_date": "2026-12-01"}]},
            {"cycle_id": "c", "repetition": 2, "prompt_id": "P003", "prompt_category": "feature_knowledge", "provider": "groq", "model": "m", "experiment_mode": "baseline_no_search", "brand_cues": "named", "status": "success", "response_text": "No brand mentioned here."},
        ]
        truth = {("posthog", "session_replay"): {"status": "Full", "assessment_date": "2026-12-04", "evidence_record_ids": [], "source_urls": []}}
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / "results.duckdb"
            counts = persist(records, truth, db)
            self.assertEqual(counts["responses"], 2)
            persist(records, truth, db)
            con = duckdb.connect(str(db), read_only=True)
            try:
                self.assertEqual(con.execute("SELECT COUNT(*) FROM run_responses").fetchone()[0], 2)
                self.assertEqual(con.execute("SELECT COUNT(*) FROM search_sources").fetchone()[0], 1)
                rate = con.execute("SELECT visibility_rate FROM v_brand_visibility WHERE vendor_id='posthog'").fetchone()[0]
                self.assertEqual(rate, 0.5)
                zero_rate = con.execute("SELECT visibility_rate FROM v_brand_visibility WHERE vendor_id='pendo'").fetchone()[0]
                self.assertEqual(zero_rate, 0.0)
                self.assertEqual(con.execute("SELECT status_comparison FROM capability_claims").fetchone()[0], "match")
                self.assertIn("raw_record_json", [row[0] for row in con.execute("DESCRIBE run_responses").fetchall()])
            finally:
                con.close()


if __name__ == "__main__":
    unittest.main()
