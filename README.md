# ProductBench

**Benchmark product analytics platforms.**

Compare product analytics capabilities, understand platform trade-offs, and inspect the evidence behind each assessment. The current comparison covers PostHog, Amplitude, Mixpanel and Pendo across 15 capabilities.

ProductBench is the user-facing comparison product within the broader GEO-to-Product Journey Analytics portfolio project. The wider project separately studies AI-generated product visibility, AI-referred website acquisition and visitor engagement; these are distinct evidence streams and are not treated as causal.

## Project Documentation

- [Project Goals](docs/PROJECT_GOALS.md)
- [Project Execution Plan](docs/PROJECT_EXECUTION_PLAN.md)
- [Project Specification](docs/PROJECT_SPEC.md)
- [Project Progress and Restart Notes](docs/PROJECT_PROGRESS.md)
- [GEO response processing and evaluation](docs/GEO_PROCESSING.md)

## Repository data

GEO benchmark outputs and derived analytical data are stored locally under `collected_geo_data/`:

- `collected_geo_data/raw/` — preserved raw JSONL responses.
- `collected_geo_data/processed/` — structured DuckDB analytical data.

Collected data is excluded from Git and should be backed up separately. GitHub Actions benchmark artifacts are retained for 90 days. Static platform and capability data used by ProductBench belongs under `product/data/` and `docs/research/`.

## Project components

- `product/` — ProductBench, the user-facing Astro product.
- `collector/` — versioned prompt library and fixed-provider GEO benchmark runner (Groq, Cloudflare Workers AI and Cohere).
- `data_pipeline/` — deterministic response extraction, assessment comparison and DuckDB persistence.
- `analytics_engineering/` — dbt + DuckDB transformations, tests and analytical models.
- `collected_geo_data/` — local raw JSONL and processed analytical data.
- `docs/` — project planning, methodology and progress records.

Data flow: provider APIs → collector → raw JSONL → Python processing → DuckDB → analytics engineering → findings. GA4 measures ProductBench visitor behaviour separately; do not conflate GEO observations with website events.


## Vendor research evidence collection

The existing vendor page probe can prepare a review queue from official product and documentation URLs. See [Vendor research evidence collector](docs/VENDOR_RESEARCH_COLLECTOR.md). It preserves source captures and emits candidate passages; it never changes the approved truth dataset automatically.
