# GEO-to-Product Journey Analytics

Measuring generative engine visibility, AI-driven acquisition and downstream product engagement using GEO, GA4 and Python.

## Project Documentation

- [Project Goals](docs/PROJECT_GOALS.md)
- [Project Execution Plan](docs/PROJECT_EXECUTION_PLAN.md)
- [Project Specification](docs/PROJECT_SPEC.md)
- [Project Progress and Restart Notes](docs/PROJECT_PROGRESS.md)

## Repository data

GEO prompt-runner outputs and derived analytical data are stored locally under collected_geo_data/:

- collected_geo_data/raw/ — append-only raw JSONL responses.
- collected_geo_data/processed/ — structured outputs and DuckDB data.

Collected data is excluded from Git and should be backed up separately. Static platform and capability data used by the product belongs under product/data/.

## Project components

- `product/` — user-facing Astro product.
- `collector/` — Gemini prompt library and GEO response collection.
- `data_pipeline/` — Python validation and processing into DuckDB.
- `analytics_engineering/` — dbt + DuckDB transformations, tests and analytical models.
- `collected_geo_data/` — local raw JSONL and processed analytical data.
- `docs/` — project planning, specification and progress records.

Data flow: Gemini API → collector → raw JSONL → data_pipeline → DuckDB → analytics_engineering (dbt) → findings. GA4 measures product visitor behaviour separately; do not conflate GEO observations with website events.
