# ProductBench dashboard data

The ProductBench site is a static Astro application on GitHub Pages. Dashboard pages read generated JSON from `product/src/data/`; browsers do not connect directly to provider APIs, DuckDB or GA4.

## GEO benchmark

After processing a raw benchmark JSONL file into DuckDB, export the dashboard snapshot:

```bash
python data_pipeline/src/export_geo_dashboard.py \
  --database collected_geo_data/processed/<run-name>.duckdb
```

The exporter publishes aggregate response counts, provider response/latency summaries, status concordance and response-level brand visibility. It does not publish raw model responses, search snippets, candidate claim text or user data.

The GitHub Actions GEO benchmark workflow runs collection, processing and export. On a successful run from `main`, it commits the updated `product/src/data/geo-dashboard.json` snapshot.

## GA4 website analytics

GA4 data is refreshed manually from five tabs in one saved GA4 Free-form Exploration. Use the same date range for all tabs and export:

| File | Exploration row dimension |
|---|---|
| `daily_performance.csv` | Date |
| `acquisition_channels.csv` | Session default channel group |
| `landing_pages.csv` | Landing page + query string |
| `devices.csv` | Device category |
| `countries.csv` | Country |

Keep the GA4 metadata preamble and Grand total row. Put the five files in `data/ga4/` at the repository root.

Run the importer:

```bash
python analytics_engineering/import_ga4_csv.py
```

Optional input/output paths:

```bash
python analytics_engineering/import_ga4_csv.py \
  --input-dir /path/to/ga4-exports \
  --output product/src/data/ga4-dashboard.json
```

The importer validates the property name (default `ProductBench`), columns, reporting period and matching Grand total metrics. It rejects exports from another property. Landing-page query strings and fragments are removed from the public snapshot.

Run tests:

```bash
python -m unittest analytics_engineering.tests.test_import_ga4_csv
```

Review the generated JSON and commit only `product/src/data/ga4-dashboard.json`. Do not commit source CSV exports; they may contain query-string data or property information. Until a ProductBench export is imported, the page shows an explicit no-data state rather than portfolio or synthetic traffic.

## Vendor referral attribution

Intentional outbound links to PostHog, Amplitude, Mixpanel and Pendo receive:
- `utm_source=productbench`
- `utm_medium=referral`
- `utm_campaign=vendor_discovery`
- `utm_content=<vendor_id>`

ProductBench GA4 also receives `vendor_outbound_click` with `vendor_id`, `link_url` and `source_page`. This measures outbound clicks on ProductBench. Vendors can attribute incoming sessions only if their own analytics captures UTMs; ProductBench does not receive downstream conversion data.

## Refresh and publication

- GEO snapshot: automated after successful benchmark collection and processing.
- GA4 snapshot: manual Exploration CSV export, validated local import and reviewed JSON.
- Static snapshots are deployed through GitHub Pages.
- No GA4 API credentials or database connections are exposed to visitors.
