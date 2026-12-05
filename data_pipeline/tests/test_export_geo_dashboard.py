import json
import tempfile
import unittest
from pathlib import Path

import duckdb

from data_pipeline.src.export_geo_dashboard import export


class ExportGeoDashboardTests(unittest.TestCase):
    def test_exports_aggregated_metrics_and_visibility(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            database = root / "test.duckdb"
            output = root / "geo-dashboard.json"
            con = duckdb.connect(str(database))
            con.execute("""
                CREATE TABLE run_responses (
                    response_key VARCHAR, provider VARCHAR, model VARCHAR,
                    experiment_mode VARCHAR, prompt_id VARCHAR, status VARCHAR,
                    latency_seconds DOUBLE
                )
            """)
            con.execute("""
                INSERT INTO run_responses VALUES
                ('r1','groq','model-a','baseline_no_search','P001','success',1.2),
                ('r2','groq','model-a','baseline_no_search','P002','success',1.8),
                ('r3','cohere','model-b','baseline_no_search','P001','error',NULL)
            """)
            con.execute("CREATE TABLE brand_mentions (response_key VARCHAR, vendor_id VARCHAR)")
            con.execute("INSERT INTO brand_mentions VALUES ('r1','posthog')")
            con.execute("CREATE TABLE response_urls (url VARCHAR)")
            con.execute("INSERT INTO response_urls VALUES ('https://example.com')")
            con.execute("CREATE TABLE capability_claims (claim_id VARCHAR, response_key VARCHAR, status_comparison VARCHAR)")
            con.execute("INSERT INTO capability_claims VALUES ('c1','r1','match'),('c2','r2','mismatch'),('c3','r3','not_comparable')")
            con.execute("CREATE TABLE search_sources (url VARCHAR)")
            con.execute("INSERT INTO search_sources VALUES ('https://example.com/source')")
            con.execute("""
                CREATE VIEW v_brand_visibility AS
                SELECT 'baseline_no_search' AS experiment_mode, 'posthog' AS vendor_id,
                       1 AS responses_mentioning_vendor, 2 AS successful_response_count,
                       0.5 AS visibility_rate
            """)
            con.close()

            payload = export(database, output, "run-123")
            saved = json.loads(output.read_text(encoding="utf-8"))

            self.assertEqual(payload, saved)
            self.assertEqual(payload["run_id"], "run-123")
            self.assertEqual(len(payload["runs"]), 1)
            self.assertEqual(payload["runs"][0]["run_id"], "run-123")
            self.assertEqual(payload["prompt_count"], 2)
            self.assertEqual(payload["provider_count"], 2)
            self.assertEqual(payload["metrics"]["responses"], 3)
            self.assertEqual(payload["metrics"]["successful_responses"], 2)
            self.assertEqual(payload["metrics"]["brand_mentions"], 1)
            self.assertEqual(payload["metrics"]["candidate_claims"], 3)
            self.assertEqual(payload["metrics"]["status_concordance"]["candidate_claims"], 3)
            self.assertEqual(payload["metrics"]["status_concordance"]["comparable_claims"], 2)
            self.assertEqual(payload["metrics"]["status_concordance"]["status_matches"], 1)
            self.assertEqual(payload["metrics"]["status_concordance"]["status_mismatches"], 1)
            self.assertEqual(payload["metrics"]["status_concordance"]["not_comparable"], 1)
            self.assertEqual(payload["metrics"]["status_concordance"]["status_concordance_rate"], 0.5)
            groq = next(item for item in payload["providers"] if item["provider"] == "groq")
            self.assertEqual(groq["response_count"], 2)
            self.assertEqual(payload["vendor_visibility"][0]["visibility_rate"], 0.5)


if __name__ == "__main__":
    unittest.main()
