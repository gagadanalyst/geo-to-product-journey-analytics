# ProductBench GA4 setup

ProductBench uses its own GA4 property and web stream, separate from the portfolio website.

## Local configuration

From the repository root:

```bash
cp product/.env.example product/.env
```

Set `PUBLIC_GA_MEASUREMENT_ID` in `product/.env` to the ProductBench stream ID. The local `.env` file is ignored by Git.

Start the site from the product directory:

```bash
cd product
npm install
npm run dev
```

GA4 is disabled when the variable is absent. Local development enables GA4 debug mode; production builds do not. The Measurement ID is public configuration, not an API secret.

## Event map

| Event | Trigger | Parameters |
|---|---|---|
| `page_view` | GA4 automatic page view on page load | GA4 page context |
| `comparison_search` | A non-empty capability search is committed | `search_active` |
| `comparison_filter_used` | Capability checkbox, Select all or Clear changes selection | `capability_id`, `selection_action`, `selected_count`; bulk actions use `filter_action` |
| `assessment_detail_opened` | Visitor expands a “What it means” explanation | `capability_id` |
| `evidence_link_clicked` | Visitor opens vendor capability documentation | `platform_id`, `capability_id`, `resource_type` |
| `methodology_opened` | Visitor opens methodology from navigation or footer | No custom parameters |

Search text is deliberately not sent to GA4. Custom events contain no names, email addresses, free-form text or other personally identifying information.

## Local verification

1. Run the site with the local Measurement ID configured.
2. Use the comparison controls, expand a capability explanation, open a vendor documentation link and visit the methodology page.
3. In GA4, open **Admin → Data display → DebugView** (or DebugView under Reports, depending on the current Analytics UI).
4. Confirm the events above appear. Browser privacy settings or extensions may block analytics requests.
5. Check Realtime as well, allowing for normal reporting latency.

The `page_view` event is sent by GA4 configuration and is not duplicated by custom handlers.

## Deployment configuration

Before the eventual GitHub Pages deployment, add a repository Actions variable named `PUBLIC_GA_MEASUREMENT_ID` with the ProductBench stream ID and expose it to the Astro build. Do not commit the local `product/.env` file.
