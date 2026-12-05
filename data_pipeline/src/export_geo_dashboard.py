#!/usr/bin/env python3
"""Export safe, aggregated GEO benchmark metrics for the static ProductBench site."""
from __future__ import annotations

import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parents[2]
VENDOR_NAMES = {"posthog": "PostHog", "amplitude": "Amplitude", "mixpanel": "Mixpanel", "pendo": "Pendo"}


def export(database: Path, output: Path, run_id: str | None = None) -> dict:
    con = duckdb.connect(str(database), read_only=True)
    try:
        counts = con.execute("""
            SELECT COUNT(*) AS responses,
                   COUNT(*) FILTER (WHERE status='success') AS successful_responses,
                   (SELECT COUNT(*) FROM brand_mentions) AS brand_mentions,
                   (SELECT COUNT(*) FROM response_urls) AS urls,
                   (SELECT COUNT(*) FROM capability_claims) AS candidate_claims,
                   (SELECT COUNT(*) FROM search_sources) AS search_sources,
                   COUNT(DISTINCT prompt_id) AS prompt_count,
                   COUNT(DISTINCT provider) AS provider_count
            FROM run_responses
        """).fetchone()
        modes = con.execute("SELECT DISTINCT experiment_mode FROM run_responses ORDER BY experiment_mode").fetchall()
        mode = modes[0][0] if len(modes) == 1 else "multiple"
        providers = con.execute("""
            SELECT provider, model, experiment_mode, COUNT(*) AS response_count,
                   COUNT(*) FILTER (WHERE status='success') AS successful_responses,
                   AVG(latency_seconds) FILTER (WHERE status='success') AS avg_latency_seconds
            FROM run_responses GROUP BY ALL ORDER BY experiment_mode, provider
        """).fetchall()
        visibility = con.execute("""
            SELECT experiment_mode, vendor_id,
                   SUM(responses_mentioning_vendor) AS responses_mentioning_vendor,
                   SUM(successful_response_count) AS successful_response_count,
                   SUM(responses_mentioning_vendor) * 1.0 /
                     NULLIF(SUM(successful_response_count), 0) AS visibility_rate
            FROM v_brand_visibility
            GROUP BY experiment_mode, vendor_id
            ORDER BY experiment_mode, vendor_id
        """).fetchall()
        status_concordance = con.execute("""
            SELECT r.experiment_mode,
                   COUNT(*) AS candidate_claims,
                   COUNT(*) FILTER (WHERE c.status_comparison IN ('match', 'mismatch')) AS comparable_claims,
                   COUNT(*) FILTER (WHERE c.status_comparison = 'match') AS status_matches,
                   COUNT(*) FILTER (WHERE c.status_comparison = 'mismatch') AS status_mismatches,
                   COUNT(*) FILTER (WHERE c.status_comparison = 'not_comparable') AS not_comparable,
                   COUNT(*) FILTER (WHERE c.status_comparison = 'match') * 1.0 /
                     NULLIF(COUNT(*) FILTER (WHERE c.status_comparison IN ('match', 'mismatch')), 0)
                     AS status_concordance_rate
            FROM capability_claims c
            JOIN run_responses r USING (response_key)
            GROUP BY r.experiment_mode
            ORDER BY r.experiment_mode
        """).fetchall()
        provider_rows = [
            {"provider": row[0], "model": row[1], "experiment_mode": row[2],
             "response_count": row[3], "successful_responses": row[4],
             "avg_latency_seconds": round(row[5], 3) if row[5] is not None else None}
            for row in providers
        ]
        visibility_rows = [
            {"experiment_mode": row[0], "vendor_id": row[1],
             "vendor_name": VENDOR_NAMES.get(row[1], row[1]),
             "responses_mentioning_vendor": row[2], "successful_response_count": row[3],
             "visibility_rate": round(row[4], 5) if row[4] is not None else None}
            for row in visibility
        ]
        concordance_by_mode = {
            row[0]: {
                "candidate_claims": row[1],
                "comparable_claims": row[2],
                "status_matches": row[3],
                "status_mismatches": row[4],
                "not_comparable": row[5],
                "status_concordance_rate": round(row[6], 5) if row[6] is not None else None,
            }
            for row in status_concordance
        }
        current_run = {
            "run_id": run_id or os.getenv("GITHUB_RUN_ID"),
            "experiment_mode": mode, "experiment_modes": [item[0] for item in modes],
            "prompt_count": counts[6], "provider_count": counts[7],
            "updated_at": datetime.now(timezone.utc).isoformat(),
            "metrics": {"responses": counts[0], "successful_responses": counts[1],
                        "brand_mentions": counts[2], "urls": counts[3],
                        "candidate_claims": counts[4], "search_sources": counts[5],
                        "status_concordance": concordance_by_mode.get(mode) if mode != "multiple" else concordance_by_mode},
            "providers": provider_rows, "vendor_visibility": visibility_rows,
        }
        previous_runs = []
        if output.exists():
            try:
                previous = json.loads(output.read_text(encoding="utf-8"))
                previous_runs = previous.get("runs", [])
            except (OSError, json.JSONDecodeError, AttributeError):
                previous_runs = []
        history = [item for item in previous_runs if item.get("run_id") != current_run["run_id"]]
        history.append(current_run)
        payload = {"schema_version": 1, "status": "ready", **current_run, "runs": history[-30:] }
    finally:
        con.close()
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return payload


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--database", required=True, type=Path)
    parser.add_argument("--output", type=Path, default=ROOT / "product/src/data/geo-dashboard.json")
    parser.add_argument("--run-id")
    args = parser.parse_args()
    payload = export(args.database, args.output, args.run_id)
    print(json.dumps({"output": str(args.output), "run_id": payload["run_id"],
                      "responses": payload["metrics"]["responses"],
                      "providers": payload["provider_count"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
