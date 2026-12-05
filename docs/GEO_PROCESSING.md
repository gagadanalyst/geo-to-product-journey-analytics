# GEO response processing and evaluation

## Run locally

Install the DuckDB dependency:

```bash
python -m pip install -r requirements-analytics.txt
```

Process one raw benchmark JSONL file:

```bash
python data_pipeline/src/process_geo_results.py \
  --input collected_geo_data/raw/<run-file>.jsonl \
  --database collected_geo_data/processed/<run-name>.duckdb
```

Export a static dashboard snapshot:

```bash
python data_pipeline/src/export_geo_dashboard.py \
  --database collected_geo_data/processed/<run-name>.duckdb
```

The processor reads the four versioned ProductBench assessment datasets under `docs/research/assessments/`. It does not modify raw JSONL input. Processing the same input is idempotent for the same response keys.

## DuckDB tables

| Table | Grain | Purpose |
|---|---|---|
| `run_responses` | One prompt/provider/model/repetition response | Full response text, metadata, errors and original JSON record |
| `brand_mentions` | Response × vendor | Literal brand occurrence count and first position; URL hostnames excluded |
| `response_urls` | Response × URL × source line | Literal URLs, hostname and surrounding line; not citation validation |
| `capability_claims` | Response × vendor × capability × source line | Candidate line, optional explicit status, truth status and traceable truth evidence |
| `search_sources` | Response × source rank | Retrieved search result metadata for search-assisted responses |

Views include `v_brand_visibility`, `v_prompt_provider_summary`, `v_status_evaluation` and `v_status_consistency`. The visibility view uses response-level presence; the status views compare only unambiguous explicit status observations. Consistency is NULL when fewer than two repetitions provide a status.

## Interpretation limits

Extraction is deterministic and heuristic, not a semantic fact-checker. It detects vendor/capability keyword co-occurrence on a response line. A line may contain more than one capability or vendor, so candidate lines require review.

Status comparison is performed only when a single unambiguous `Full`, `Partial`, `None` or `Unknown` label is present. Unknown and None remain distinct. The ProductBench assessment is a comparison reference, not independent proof that a model statement is factually true or false.

Response URLs are recorded, not fetched or checked for reachability or claim support. Tavily URLs/snippets are also not independently fact-checked. Do not present source counts as evidence quality.

## Search-assisted experiment

- `baseline_no_search`: no external search request.
- `search_assisted`: Tavily Search (general topic, basic depth) retrieves up to five results per prompt and repetition. The same prompt-level result set is shared across all three providers.

The original versioned prompt is preserved; retrieved context is appended to the model request. Search failures or empty usable result sets fail that response record; there is no silent fallback to baseline.

Configure `TAVILY_API_KEY` locally or as a GitHub Actions secret for search-assisted mode. Example:

```bash
python collector/src/run_geo_benchmark.py --experiment-mode search_assisted --repetitions 1
```

Each JSONL response preserves experiment mode, search provider/configuration, query, retrieved result metadata and the unmodified model response. Retrieved context is external and untrusted.
