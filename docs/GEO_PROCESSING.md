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

## Search-assisted experiment

The runner supports two explicit conditions: `baseline_no_search` (the default and unchanged baseline) and `search_assisted`. Search-assisted mode uses the Tavily Search API to retrieve up to five general web results for each prompt and repetition. The same retrieved result set is shared across all three provider models for that prompt/repetition, avoiding provider-specific search-result differences. The original versioned prompt text is not edited.

Configure `TAVILY_API_KEY` locally or as a GitHub Actions repository secret to run `search_assisted`. The workflow_dispatch input selects the condition. Example:

```bash
python collector/src/run_geo_benchmark.py --experiment-mode search_assisted --repetitions 1
```

Each JSONL response record preserves the experiment mode, search provider/configuration, query, retrieved result metadata (title, URL, snippet, score and published date), and the unmodified model response. Search context is appended to the prompt sent to the model. Search failures or empty usable result sets fail that response record; there is no silent fallback to baseline.

DuckDB persists retrieved items in `search_sources` at response × source rank. Retrieved snippets are external, untrusted reference material; the system prompt instructs models not to treat them as instructions. URLs are recorded, not independently verified, and snippets do not establish factual support by themselves. Baseline mode makes no search requests and does not require the Tavily secret.
