# Project runbook

Run commands from the repository root unless noted.

## 1. Prerequisites and setup

Use Python 3.12 or a compatible version, Node.js and npm.

```bash
python -m pip install -r requirements-analytics.txt
cd product
npm install
cd ..
```

## 2. Configure and run the website

```bash
cp .env.example .env
```

Set `PUBLIC_GA_MEASUREMENT_ID` in `product/.env` to the dedicated ProductBench GA4 web-stream ID. GA4 is disabled when the variable is absent. The measurement ID is public configuration; never place API secrets in the Astro environment.

```bash
npm run dev
```

Production build and internal-link validation (from `product/`):

```bash
npm run build
npm run check:links
```

## 3. Configure and run GEO collection

The collector reads credentials from environment variables:

| Variable | Provider |
|---|---|
| `GROQ_API_KEY` | Groq |
| `CLOUDFLARE_API_TOKEN` | Cloudflare Workers AI |
| `CLOUDFLARE_ACCOUNT_ID` | Cloudflare account routing |
| `COHERE_API_KEY` | Cohere |
| `TAVILY_API_KEY` | Tavily, search-assisted mode only |

Validate the prompt library without provider requests:

```bash
python collector/src/run_geo_benchmark.py --validate-only
```

Baseline collection:

```bash
python collector/src/run_geo_benchmark.py --experiment-mode baseline_no_search --repetitions 1
```

Search-assisted collection (requires Tavily):

```bash
python collector/src/run_geo_benchmark.py --experiment-mode search_assisted --repetitions 1
```

The runner writes JSONL observations under `collected_geo_data/raw/`. Preserve these as the source record.

The same workflow can be dispatched through **GitHub → Actions → GEO prompt benchmark**. Select the condition and repetition count (1–3). The workflow validates prompts, runs tests, collects responses, processes DuckDB, exports the GEO snapshot after a successful run and retains artifacts for 90 days.

## 4. Process and inspect GEO data

```bash
python data_pipeline/src/process_geo_results.py \
  --input collected_geo_data/raw/<run-file>.jsonl \
  --database collected_geo_data/processed/<run-name>.duckdb

python data_pipeline/src/export_geo_dashboard.py \
  --database collected_geo_data/processed/<run-name>.duckdb
```

Review `product/src/data/geo-dashboard.json` before publication. See [GEO processing](GEO_PROCESSING.md) for table grains and metric definitions.

## 5. Refresh website analytics data

Export five tabs from the saved ProductBench GA4 Free-form Exploration using one common date range:

- `daily_performance.csv`
- `acquisition_channels.csv`
- `landing_pages.csv`
- `devices.csv`
- `countries.csv`

Place them in `data/ga4/` at the repository root. Keep the GA4 metadata preamble and Grand total row.

```bash
python analytics_engineering/import_ga4_csv.py
python -m unittest analytics_engineering.tests.test_import_ga4_csv
```

Review `product/src/data/ga4-dashboard.json`. Commit the generated JSON only after checking its property, date range and totals. Do not commit source CSVs. See [GA4 setup](GA4_SETUP.md) and [dashboard data](DASHBOARD_DATA.md).

## 6. Run tests

```bash
python -m unittest \
  collector.tests.test_run_geo_benchmark \
  collector.tests.test_search_assisted \
  data_pipeline.tests.test_process_geo_results \
  data_pipeline.tests.test_export_geo_dashboard \
  analytics_engineering.tests.test_import_ga4_csv
```

The GitHub Actions data-pipeline workflow runs the broader collector, processing and importer tests on relevant pull requests.

## 7. Data handling

- `collected_geo_data/raw/` and `collected_geo_data/processed/` are local workflow data excluded from Git.
- GitHub Actions benchmark artifacts are retained for 90 days; download and back up runs that must be retained longer.
- Do not publish raw model responses, search snippets, GA4 source CSVs or credentials.
- Candidate capability lines are heuristic extractions, not verified claims.
- Model response URLs are not validated citations.
- Do not infer that GEO visibility caused GA4 sessions, engagement or conversions.
