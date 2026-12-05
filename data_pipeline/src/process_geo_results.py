#!/usr/bin/env python3
"""Deterministically extract GEO response signals and persist them in DuckDB.

This is a candidate-extraction/evaluation aid, not an LLM fact checker. Raw response
text is retained unchanged; extracted claims and status comparisons are heuristic.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any, Iterable
from urllib.parse import urlsplit

import duckdb

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_ASSESSMENTS = ROOT / "docs/research/assessments"
VENDORS = {
    "posthog": [r"post\s*hog"],
    "amplitude": [r"amplitude"],
    "mixpanel": [r"mixpanel"],
    "pendo": [r"pendo"],
}
CAPABILITY_TERMS = {
    "event_analytics": [r"event analytics?", r"event tracking", r"track(?:ing)? events?"],
    "funnels": [r"funnels?", r"conversion analysis"],
    "retention_analysis": [r"retention(?: analysis)?", r"stickiness"],
    "user_segmentation": [r"user segmentation", r"cohorts?", r"segments?"],
    "user_journeys": [r"user journeys?", r"journey maps?", r"paths?", r"flows?"],
    "session_replay": [r"session replay", r"session recordings?", r"replay recordings?"],
    "heatmaps": [r"heatmaps?", r"clickmaps?", r"scrollmaps?"],
    "ab_testing": [r"a\s*/\s*b tests?", r"experimentation", r"experiments?"],
    "feature_flags": [r"feature flags?", r"feature toggles?"],
    "in_app_guidance_onboarding": [r"in[- ]app guidance", r"onboarding", r"product tours?", r"walkthroughs?", r"tooltips?"],
    "surveys_feedback": [r"surveys?", r"feedback collection", r"user feedback", r"nps"],
    "apis": [r"\bapis?\b", r"application programming interface"],
    "data_export": [r"data exports?", r"export(?:ing)? data", r"bulk exports?"],
    "data_warehouse_integration": [r"data warehouses?", r"warehouse integration", r"snowflake", r"bigquery", r"redshift"],
    "third_party_data_integration": [r"third[- ]party integrations?", r"integrations?", r"connectors?", r"data sources?"],
}
STATUS_RE = __import__("re").compile(r"(?<![A-Za-z])(Full|Partial|None|Unknown)(?![A-Za-z])", __import__("re").I)
URL_RE = __import__("re").compile(r"https?://[^\s<>\"']+", __import__("re").I)
TRAILING_URL_PUNCTUATION = ".,;:!?)]}"


def compile_patterns(mapping: dict[str, list[str]]) -> dict[str, list[Any]]:
    import re
    return {key: [re.compile(p, re.I) for p in patterns] for key, patterns in mapping.items()}


VENDOR_PATTERNS = compile_patterns(VENDORS)
CAPABILITY_PATTERNS = compile_patterns(CAPABILITY_TERMS)


def load_truth(assessments_dir: Path) -> dict[tuple[str, str], dict[str, Any]]:
    truth: dict[tuple[str, str], dict[str, Any]] = {}
    for path in sorted(assessments_dir.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        vendor_id = data["vendor_id"]
        for item in data.get("capabilities", []):
            key = (vendor_id, item["capability_id"])
            if key in truth:
                raise ValueError(f"Duplicate truth assessment: {key}")
            if item.get("status") not in {"Full", "Partial", "None", "Unknown"}:
                raise ValueError(f"Unsupported truth status for {key}: {item.get('status')}")
            truth[key] = {
                "status": item["status"],
                "assessment_date": item.get("assessment_date", data.get("assessment_date")),
                "evidence_record_ids": item.get("evidence_record_ids", []),
                "source_urls": item.get("source_urls", []),
            }
    if len(truth) != 60:
        raise ValueError(f"Expected 60 vendor-capability assessments; found {len(truth)}")
    return truth


def response_key(record: dict[str, Any]) -> str:
    parts = [record.get(k, "") for k in ("cycle_id", "repetition", "prompt_id", "provider", "model", "experiment_mode")]
    return hashlib.sha256("|".join(map(str, parts)).encode()).hexdigest()


def iter_lines(text: str) -> Iterable[tuple[int, str]]:
    for line_no, line in enumerate(text.splitlines(), 1):
        clean = line.strip()
        if clean:
            yield line_no, clean


def extract_record(record: dict[str, Any], truth: dict[tuple[str, str], dict[str, Any]]) -> dict[str, list[dict[str, Any]]]:
    import re
    text = record.get("response_text") or ""
    key = response_key(record)
    mentions: list[dict[str, Any]] = []
    urls: list[dict[str, Any]] = []
    claims: list[dict[str, Any]] = []

    # A vendor domain in a citation does not itself count as an in-answer mention.
    text_without_urls = URL_RE.sub(lambda match: " " * len(match.group(0)), text)
    for vendor_id, patterns in VENDOR_PATTERNS.items():
        positions = [m.start() for pattern in patterns for m in pattern.finditer(text_without_urls)]
        if positions:
            mentions.append({"response_key": key, "vendor_id": vendor_id, "mention_count": len(positions), "first_position": min(positions)})

    for line_no, line in iter_lines(text):
        line_without_urls = URL_RE.sub(lambda match: " " * len(match.group(0)), line)
        for match in URL_RE.finditer(line):
            url = match.group(0).rstrip(TRAILING_URL_PUNCTUATION)
            if url:
                urls.append({"response_key": key, "line_number": line_no, "url": url, "source_domain": urlsplit(url).hostname, "context": line[:1200]})

        vendors_here = [vendor for vendor, patterns in VENDOR_PATTERNS.items() if any(p.search(line_without_urls) for p in patterns)]
        caps_here = [cap for cap, patterns in CAPABILITY_PATTERNS.items() if any(p.search(line_without_urls) for p in patterns)]
        if not vendors_here or not caps_here:
            continue
        statuses = [m.group(1).title() for m in STATUS_RE.finditer(line_without_urls)]
        # Multiple distinct labels on a line are ambiguous and not evaluated.
        candidate_status = statuses[0] if len(set(statuses)) == 1 and statuses else None
        for vendor_id in vendors_here:
            for capability_id in caps_here:
                reference = truth.get((vendor_id, capability_id))
                truth_status = reference["status"] if reference else None
                if candidate_status is None or truth_status is None:
                    comparison = "not_comparable"
                elif candidate_status == truth_status:
                    comparison = "match"
                else:
                    comparison = "mismatch"
                claim_id = hashlib.sha256(f"{key}|{line_no}|{vendor_id}|{capability_id}".encode()).hexdigest()
                claims.append({
                    "claim_id": claim_id,
                    "response_key": key,
                    "line_number": line_no,
                    "vendor_id": vendor_id,
                    "capability_id": capability_id,
                    "claim_text": line[:2000],
                    "stated_status": candidate_status,
                    "truth_status": truth_status,
                    "status_comparison": comparison,
                    "truth_assessment_date": reference["assessment_date"] if reference else None,
                    "truth_evidence_record_ids": reference["evidence_record_ids"] if reference else [],
                    "truth_source_urls": reference["source_urls"] if reference else [],
                    "extraction_method": "line_keyword_cooccurrence_v1",
                })

    seen_urls = set()
    unique_urls = []
    for item in urls:
        token = (item["line_number"], item["url"])
        if token not in seen_urls:
            seen_urls.add(token)
            unique_urls.append(item)
    return {"mentions": mentions, "urls": unique_urls, "claims": claims}


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    records = []
    with path.open(encoding="utf-8") as stream:
        for line_no, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid JSON on line {line_no}: {exc}") from exc
            required = ("cycle_id", "prompt_id", "provider", "model", "experiment_mode", "status")
            missing = [field for field in required if not record.get(field)]
            if missing:
                raise ValueError(f"Line {line_no} missing required fields: {', '.join(missing)}")
            records.append(record)
    if not records:
        raise ValueError("Input JSONL contains no records")
    return records


def persist(records: list[dict[str, Any]], truth: dict[tuple[str, str], dict[str, Any]], database: Path) -> dict[str, int]:
    database.parent.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect(str(database))
    try:
        con.execute("""
            CREATE TABLE IF NOT EXISTS run_responses (
                response_key VARCHAR PRIMARY KEY, cycle_id VARCHAR, repetition INTEGER,
                prompt_id VARCHAR, prompt_version VARCHAR, prompt_category VARCHAR,
                brand_cues VARCHAR, capability_ids JSON, provider VARCHAR, model VARCHAR,
                experiment_mode VARCHAR, started_at_utc TIMESTAMPTZ, completed_at_utc TIMESTAMPTZ,
                latency_seconds DOUBLE, status VARCHAR, generation_settings JSON,
                response_text VARCHAR, error VARCHAR, error_details JSON, raw_record_json JSON
            )
        """)
        con.execute("""
            CREATE TABLE IF NOT EXISTS search_sources (
                response_key VARCHAR, source_rank INTEGER, title VARCHAR, url VARCHAR,
                content VARCHAR, score DOUBLE, published_date VARCHAR,
                PRIMARY KEY(response_key, source_rank, url)
            )
        """)
        con.execute("""
            CREATE TABLE IF NOT EXISTS brand_mentions (
                response_key VARCHAR, vendor_id VARCHAR, mention_count INTEGER, first_position INTEGER,
                PRIMARY KEY(response_key, vendor_id)
            )
        """)
        con.execute("""
            CREATE TABLE IF NOT EXISTS response_urls (
                response_key VARCHAR, line_number INTEGER, url VARCHAR, source_domain VARCHAR, context VARCHAR,
                PRIMARY KEY(response_key, line_number, url)
            )
        """)
        con.execute("""
            CREATE TABLE IF NOT EXISTS capability_claims (
                claim_id VARCHAR PRIMARY KEY, response_key VARCHAR, line_number INTEGER,
                vendor_id VARCHAR, capability_id VARCHAR, claim_text VARCHAR,
                stated_status VARCHAR, truth_status VARCHAR, status_comparison VARCHAR,
                truth_assessment_date DATE, truth_evidence_record_ids JSON, truth_source_urls JSON,
                extraction_method VARCHAR
            )
        """)
        for record in records:
            key = response_key(record)
            extracted = extract_record(record, truth)
            # Reprocessing the same response key replaces all derived rows too.
            con.execute("DELETE FROM search_sources WHERE response_key=?", [key])
            con.execute("DELETE FROM brand_mentions WHERE response_key=?", [key])
            con.execute("DELETE FROM response_urls WHERE response_key=?", [key])
            con.execute("DELETE FROM capability_claims WHERE response_key=?", [key])
            con.execute("""INSERT OR REPLACE INTO run_responses VALUES (
                ?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?
            )""", [
                key, record.get("cycle_id"), record.get("repetition"), record.get("prompt_id"),
                record.get("prompt_version"), record.get("prompt_category"), record.get("brand_cues"),
                json.dumps(record.get("capability_ids", [])), record.get("provider"), record.get("model"),
                record.get("experiment_mode"), record.get("started_at_utc"), record.get("completed_at_utc"),
                record.get("latency_seconds"), record.get("status"), json.dumps(record.get("generation_settings")) if record.get("generation_settings") is not None else None,
                record.get("response_text"), record.get("error"), json.dumps(record.get("error_details")) if record.get("error_details") is not None else None,
                json.dumps(record, ensure_ascii=False),
            ])
            for rank, source in enumerate(record.get("search_results") or [], 1):
                con.execute(
                    "INSERT OR REPLACE INTO search_sources VALUES (?,?,?,?,?,?,?)",
                    [key, rank, source.get("title"), source.get("url"), source.get("content"),
                     source.get("score"), source.get("published_date")],
                )
            for item in extracted["mentions"]:
                con.execute("INSERT OR REPLACE INTO brand_mentions VALUES (?,?,?,?)", [item["response_key"], item["vendor_id"], item["mention_count"], item["first_position"]])
            for item in extracted["urls"]:
                con.execute("INSERT OR REPLACE INTO response_urls VALUES (?,?,?,?,?)", [item["response_key"], item["line_number"], item["url"], item["source_domain"], item["context"]])
            for item in extracted["claims"]:
                con.execute("INSERT OR REPLACE INTO capability_claims VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)", [
                    item["claim_id"], item["response_key"], item["line_number"], item["vendor_id"], item["capability_id"],
                    item["claim_text"], item["stated_status"], item["truth_status"], item["status_comparison"],
                    item["truth_assessment_date"], json.dumps(item["truth_evidence_record_ids"]), json.dumps(item["truth_source_urls"]), item["extraction_method"],
                ])
        con.execute("""
            CREATE OR REPLACE VIEW v_brand_visibility AS
            WITH denominators AS (
                SELECT provider, model, experiment_mode, prompt_id, prompt_category, brand_cues,
                       COUNT(*) FILTER (WHERE status='success') AS successful_response_count
                FROM run_responses GROUP BY ALL
            ), vendor_list AS (
                SELECT * FROM (VALUES ('posthog'), ('amplitude'), ('mixpanel'), ('pendo')) AS v(vendor_id)
            ), run_groups AS (
                SELECT DISTINCT provider, model, experiment_mode, prompt_id, prompt_category, brand_cues FROM run_responses
            ), mentions AS (
                SELECT r.provider, r.model, r.experiment_mode, r.prompt_id, r.prompt_category, r.brand_cues, m.vendor_id,
                       COUNT(DISTINCT r.response_key) FILTER (WHERE r.status='success') AS responses_mentioning_vendor,
                       SUM(m.mention_count) FILTER (WHERE r.status='success') AS total_mentions
                FROM run_responses r JOIN brand_mentions m USING(response_key)
                GROUP BY ALL
            )
            SELECT g.provider, g.model, g.experiment_mode, g.prompt_id, g.prompt_category, g.brand_cues, v.vendor_id,
                   COALESCE(m.responses_mentioning_vendor, 0) AS responses_mentioning_vendor,
                   COALESCE(m.total_mentions, 0) AS total_mentions,
                   d.successful_response_count,
                   COALESCE(m.responses_mentioning_vendor, 0) * 1.0 /
                     NULLIF(d.successful_response_count, 0) AS visibility_rate
            FROM run_groups g CROSS JOIN vendor_list v
            JOIN denominators d USING(provider, model, experiment_mode, prompt_id, prompt_category, brand_cues)
            LEFT JOIN mentions m USING(provider, model, experiment_mode, prompt_id, prompt_category, brand_cues, vendor_id)
        """)
        con.execute("""
            CREATE OR REPLACE VIEW v_prompt_provider_summary AS
            SELECT provider, model, experiment_mode, prompt_id, brand_cues,
                   COUNT(*) AS response_count,
                   COUNT(*) FILTER (WHERE status='success') AS successful_responses,
                   COUNT(*) FILTER (WHERE status<>'success') AS failed_responses,
                   AVG(latency_seconds) FILTER (WHERE status='success') AS avg_latency_seconds,
                   COUNT(DISTINCT response_key) FILTER (WHERE status='success') AS success_sample_size
            FROM run_responses GROUP BY ALL
        """)
        con.execute("""
            CREATE OR REPLACE VIEW v_status_evaluation AS
            SELECT r.provider, r.model, r.experiment_mode, r.prompt_id, c.vendor_id, c.capability_id,
                   COUNT(*) AS candidate_claim_count,
                   COUNT(*) FILTER (WHERE c.status_comparison='match') AS status_matches,
                   COUNT(*) FILTER (WHERE c.status_comparison='mismatch') AS status_mismatches,
                   COUNT(*) FILTER (WHERE c.status_comparison='not_comparable') AS not_comparable,
                   COUNT(*) FILTER (WHERE c.status_comparison IN ('match','mismatch')) AS comparable_claims,
                   COUNT(*) FILTER (WHERE c.status_comparison='match') * 1.0 /
                     NULLIF(COUNT(*) FILTER (WHERE c.status_comparison IN ('match','mismatch')),0) AS status_concordance_rate
            FROM capability_claims c JOIN run_responses r USING(response_key)
            GROUP BY ALL
        """)
        con.execute("""
            CREATE OR REPLACE VIEW v_status_consistency AS
            WITH repeated AS (
                SELECT r.provider, r.model, r.experiment_mode, r.prompt_id, c.vendor_id, c.capability_id,
                       COUNT(DISTINCT r.repetition) AS repetition_count,
                       COUNT(DISTINCT r.repetition) FILTER (WHERE c.stated_status IS NOT NULL) AS status_repetition_count,
                       COUNT(DISTINCT c.stated_status) FILTER (WHERE c.stated_status IS NOT NULL) AS distinct_stated_statuses,
                       COUNT(*) FILTER (WHERE c.stated_status IS NOT NULL) AS stated_status_observations
                FROM capability_claims c JOIN run_responses r USING(response_key)
                WHERE r.status='success'
                GROUP BY ALL
            )
            SELECT *, CASE WHEN status_repetition_count < 2 THEN NULL
                           WHEN distinct_stated_statuses = 1 THEN TRUE ELSE FALSE END AS status_consistent
            FROM repeated
        """)
        return {
            "responses": con.execute("SELECT COUNT(*) FROM run_responses").fetchone()[0],
            "successful_responses": con.execute("SELECT COUNT(*) FROM run_responses WHERE status='success'").fetchone()[0],
            "brand_mentions": con.execute("SELECT COUNT(*) FROM brand_mentions").fetchone()[0],
            "urls": con.execute("SELECT COUNT(*) FROM response_urls").fetchone()[0],
            "candidate_claims": con.execute("SELECT COUNT(*) FROM capability_claims").fetchone()[0],
            "search_sources": con.execute("SELECT COUNT(*) FROM search_sources").fetchone()[0],
        }
    finally:
        con.close()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path, help="Raw benchmark JSONL file")
    parser.add_argument("--database", required=True, type=Path, help="DuckDB output path")
    parser.add_argument("--assessments-dir", type=Path, default=DEFAULT_ASSESSMENTS)
    args = parser.parse_args()
    try:
        records = read_jsonl(args.input)
        truth = load_truth(args.assessments_dir)
        counts = persist(records, truth, args.database)
    except Exception as exc:
        print(f"Processing failed: {exc}", file=sys.stderr)
        return 1
    print(json.dumps({"input": str(args.input), "database": str(args.database), "truth_assessments": len(truth), **counts}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
