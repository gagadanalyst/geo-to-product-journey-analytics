# ProductBench dashboard data

The ProductBench site is static Astro on GitHub Pages. Dashboard pages read generated JSON from \`product/src/data/\`; browsers do not connect to provider APIs, DuckDB or GA4.

## GEO benchmark

The manual GEO benchmark workflow processes responses into DuckDB, then runs:

\`\`\`bash
python data_pipeline/src/export_geo_dashboard.py --database collected_geo_data/processed/<run>.duckdb
\`\`\`

The exporter publishes aggregate response counts, provider response/latency summaries and brand visibility rates. It does not publish raw model responses, search snippets, claim text or user data. Successful benchmark runs publish the aggregated snapshot.

## GA4 website analytics

GA4 data is refreshed manually from five tabs in one saved GA4 Free-form Exploration. No Google Cloud project, service account, API key or scheduled API workflow is required.

Export these tabs from the **ProductBench GA4 property**, using the same date range for every tab:

| File | Exploration row dimension |
| --- | --- |
| \`daily_performance.csv\` | Date |
| \`acquisition_channels.csv\` | Session default channel group |
| \`landing_pages.csv\` | Landing page + query string |
| \`devices.csv\` | Device category |
| \`countries.csv\` | Country |

Keep the GA4 metadata preamble and Grand total row. Put the five files in \`data/ga4/\`. The importer validates the property name (default \`ProductBench\`), columns, reporting period and matching Grand total metrics. It rejects exports from another property to prevent portfolio traffic being published as ProductBench data. Landing-page query strings and fragments are removed from the public snapshot.

From the repository root run:

\`\`\`bash
python analytics_engineering/import_ga4_csv.py
\`\`\`

Optional input/output paths:

\`\`\`bash
python analytics_engineering/import_ga4_csv.py --input-dir /path/to/ga4-exports --output product/src/data/ga4-dashboard.json
\`\`\`

Tests:

\`\`\`bash
python -m unittest analytics_engineering.tests.test_import_ga4_csv
\`\`\`

Review the generated JSON and commit only \`product/src/data/ga4-dashboard.json\`. Do not commit source CSV exports; they may contain query-string data or property information. Until a ProductBench export is imported, the page shows an explicit no-data state rather than portfolio or synthetic traffic.

## Vendor referral attribution

Intentional outbound links to PostHog, Amplitude, Mixpanel and Pendo receive:

- \`utm_source=productbench\`
- \`utm_medium=referral\`
- \`utm_campaign=vendor_discovery\`
- \`utm_content=<vendor_id>\`

ProductBench GA4 also receives \`vendor_outbound_click\` with \`vendor_id\`, \`link_url\` and \`source_page\`. This measures outbound clicks on ProductBench. Vendors can attribute incoming sessions only if their own analytics captures UTMs; ProductBench does not receive downstream conversion data.

For GA4 Exploration reporting, register event-scoped custom dimensions for \`vendor_id\` and \`source_page\` in GA4 Admin. The event itself can be inspected in Realtime/Events without registration.

## Refresh and deployment

- GEO: successful benchmark processing publishes the aggregated JSON snapshot.
- GA4: export the five Exploration tabs, run the local importer, review the JSON and commit the snapshot.
- A changed snapshot or product source file is deployed by GitHub Pages.
- Dashboard pages remain read-only; no API credentials are exposed to visitors.
