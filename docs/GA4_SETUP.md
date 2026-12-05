# ProductBench GA4 setup

ProductBench uses a dedicated GA4 property and web stream, separate from the portfolio website. The site sends events only when `PUBLIC_GA_MEASUREMENT_ID` is configured.

## Local configuration

From the repository root:

```bash
cp product/.env.example product/.env
```

Set `PUBLIC_GA_MEASUREMENT_ID` in `product/.env`. The local file is ignored by Git. The measurement ID is public configuration, not an API secret.

```bash
cd product
npm install
npm run dev
```

Local development enables GA4 debug mode; production builds do not.

## Implemented event map

| Event | Trigger | Parameters |
|---|---|---|
| `page_view` | GA4 automatic page view on page load | GA4 page context |
| `comparison_search` | Non-empty capability search is committed | `search_active` |
| `comparison_filter_used` | Capability selection, Select all or Clear | `capability_id`, `selection_action`, `selected_count`; bulk actions use `filter_action` |
| `assessment_detail_opened` | Visitor expands a capability explanation | `capability_id` |
| `evidence_link_clicked` | Visitor opens vendor capability documentation | `platform_id`, `capability_id`, `resource_type` |
| `methodology_opened` | Visitor opens methodology from navigation or footer | No custom parameters |
| `vendor_outbound_click` | Visitor clicks an intentional vendor link | `vendor_id`, `link_url`, `source_page` |

Search text is not sent to GA4. Custom events do not include names, email addresses, free-form text or other personally identifying information.

## Verify events

1. Run the site with the ProductBench measurement ID configured.
2. Use comparison search and filters, expand a capability explanation, open vendor documentation and navigate to methodology.
3. In GA4, inspect DebugView and Realtime.
4. Confirm the events above appear. Browser privacy settings or extensions may block analytics requests.
5. Allow for normal GA4 reporting latency before relying on standard reports.

## Deployment configuration

The GitHub Pages build receives `PUBLIC_GA_MEASUREMENT_ID` as a repository Actions variable. Do not commit `product/.env`.

## Reporting status

Website analytics data is refreshed manually from a saved GA4 Free-form Exploration. The current snapshot covers **7 November–4 December 2026** and contains zero users, sessions, page views and engaged sessions. Instrumentation is implemented, but this snapshot does not yet support meaningful engagement or funnel conclusions.

BigQuery export is deferred. See [dashboard data](DASHBOARD_DATA.md) for the CSV export/import process.
