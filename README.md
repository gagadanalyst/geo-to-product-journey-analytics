# ProductBench

**Benchmark product analytics platforms.**

Compare product analytics capabilities, understand platform trade-offs, and inspect the evidence behind each assessment. The current comparison covers PostHog, Amplitude, Mixpanel and Pendo across 15 capabilities.

ProductBench is the user-facing comparison product within the broader GEO-to-Product Journey Analytics portfolio project. The wider project separately studies AI-generated product visibility, AI-referred website acquisition and visitor engagement; these are distinct evidence streams and are not treated as causal.

## Project Documentation

- [Project Goals](docs/PROJECT_GOALS.md)
- [Project Execution Plan](docs/PROJECT_EXECUTION_PLAN.md)
- [Project Specification](docs/PROJECT_SPEC.md)
- [Project Progress and Restart Notes](docs/PROJECT_PROGRESS.md)

## Repository data

GEO prompt-runner outputs and derived analytical data are stored locally under collected_geo_data/:

- collected_geo_data/raw/ — append-only raw JSONL responses.
- collected_geo_data/processed/ — structured outputs and DuckDB data.

Collected data is excluded from Git and should be backed up separately. Static platform and capability data used by ProductBench belongs under product/data/.

## Project components

- `product/` — ProductBench, the user-facing Astro product.
- `collector/` — Gemini prompt library and GEO response collection.
- `data_pipeline/` — Python validation and processing into DuckDB.
- `analytics_engineering/` — dbt + DuckDB transformations, tests and analytical models.
- `collected_geo_data/` — local raw JSONL and processed analytical data.
- `docs/` — project planning, specification and progress records.

Data flow: Gemini API → collector → raw JSONL → data_pipeline → DuckDB → analytics_engineering (dbt) → findings. GA4 measures ProductBench visitor behaviour separately; do not conflate GEO observations with website events.
