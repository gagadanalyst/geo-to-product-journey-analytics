# GEO response processing and evaluation

## Run locally

Install the analytics dependency, then process a raw benchmark JSONL file:

\`\`\`bash
python -m pip install -r requirements-analytics.txt
python data_pipeline/src/process_geo_results.py \\
  --input collected_geo_data/raw/geo-<cycle-id>.jsonl \\
  --database collected_geo_data/processed/geo-benchmark.duckdb
\`\`\`

The script reads the four versioned ProductBench assessments from \`docs/research/assessments/\`. It expects the 60 vendor-capability assessment rows (15 capabilities × 4 vendors). It never changes the raw JSONL input. Re-running the same input is idempotent for the same response keys.

## DuckDB tables

| Table | Grain | Purpose |
|---|---|---|
| \`run_responses\` | One prompt/provider/model/repetition response | Full raw response text, metadata, errors and original JSON record |
| \`brand_mentions\` | Response × vendor | Literal brand mention count and first character position; URL hostnames are excluded |
| \`response_urls\` | Response × URL × source line | Literal URLs, hostname and surrounding line; URL presence is not citation validation |
| \`capability_claims\` | Response × vendor × capability × source line | Candidate claim text, optional explicit status, truth status and traceable truth evidence references |

Views:

- \`v_brand_visibility\`: response-level brand presence divided by all successful responses in the same provider/model/prompt/mode/cue group. Vendors with zero mentions are included.
- \`v_prompt_provider_summary\`: response counts, failures and average successful-response latency by prompt/provider/model.
- \`v_status_evaluation\`: candidate explicit status matches and mismatches against the current ProductBench assessment. It does not treat omissions as errors.
- \`v_status_consistency\`: repeated explicit status observations. Consistency is \`NULL\` when fewer than two repetitions provide a status; a single run is not scored as inconsistent.

## Interpretation limits

Extraction is deterministic and heuristic, not a semantic fact-checker. It detects vendor/capability keyword co-occurrence on a response line. A line may contain more than one capability or vendor, so candidate claims require review. The \`extraction_method\` field makes this visible. Status comparison is performed only when a single unambiguous \`Full\`, \`Partial\`, \`None\` or \`Unknown\` label is present on the line. \`Unknown\` and \`None\` remain distinct values.

The assessment status is a comparison reference, not proof that a model statement is factually true or false. The database records the assessment date, evidence record IDs and source URLs used by ProductBench so reviewers can trace the comparison. Extracted response URLs are not fetched, checked for reachability, or validated as support for the adjacent claim. No universal provider/vendor score or automatic winner is calculated.

Raw JSONL and DuckDB files are workflow artifacts/local data and remain excluded from Git. GitHub Actions retains artifacts for 90 days.
