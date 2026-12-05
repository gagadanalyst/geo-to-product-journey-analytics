# ProductBench dashboard data

The ProductBench site is static Astro on GitHub Pages. Dashboard pages read generated JSON files from `product/public/data/`; browsers do not connect to provider APIs, DuckDB or the GA4 API.

## GEO benchmark

The manual GEO benchmark workflow processes responses into DuckDB, then runs:

```bash
python data_pipeline/src/export_geo_dashboard.py --database collected_geo_data/processed/<run>.duckdb
```

The exporter publishes aggregate response counts, provider response/latency summaries and brand visibility rates. It does not publish raw model responses, search snippets, claim text or user data. A successful manual benchmark run commits the new `product/public/data/geo-dashboard.json` snapshot to `main`, which triggers the existing Pages deployment.

The dashboard labels mention and candidate-claim metrics carefully: mentions are not recommendation quality, and claim extraction is keyword co-occurrence rather than semantic verification.

## GA4 website analytics

The scheduled/manual GA4 refresh workflow uses the Google Analytics Data API with read-only scope. Configure these repository settings:

- Actions variable `GA4_PROPERTY_ID`: numeric GA4 property ID (not the Measurement ID).
- Actions secret `GA4_SERVICE_ACCOUNT_JSON`: complete service-account JSON credential.

Grant the service account Viewer access to the ProductBench GA4 property and enable the Google Analytics Data API in its Google Cloud project. The service account credential stays in GitHub Actions and is never published.

The workflow publishes only aggregate metrics and grouped report rows (daily sessions, channel groups, landing pages, device categories and countries). It does not export user-level records, identifiers or event-level data. The ProductBench web stream remains `G-J9TXB9NPF8`; the Measurement ID is used by the website tag, while the reporting API requires the numeric property ID.

If either Actions setting is missing, the scheduled workflow reports that setup is incomplete and leaves the last published snapshot unchanged.

## Refresh and deployment

- GEO: manual benchmark run; data snapshot is published after successful processing.
- GA4: daily at 11:23 UTC or manual dispatch.
- A changed JSON snapshot is committed to `main`; the existing GitHub Pages workflow builds and deploys the site.
- Dashboard pages remain read-only. No API keys or service credentials are exposed to visitors.
