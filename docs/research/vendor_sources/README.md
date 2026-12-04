# Vendor product analytics research snapshots

These are **dated research snapshots**, accessed on 2026-12-03. They summarize four captured official pages; they are not live vendor documentation and may no longer describe current products or prices.

The snapshots cover only the captured pages, not each vendor's full product suite. Original HTML response bodies and extracted JSONL remain local under `~/.local/share/geo-product-source-pilot/` and are not committed here. This set uses the validated extraction run `extraction-run-20261203T175819.688128Z`; earlier [pilot notes](../../vendor-source-pilot/README.md) describe a previous text-only stage and were left unchanged.

Evidence is limited to what a source states or links to. A page's silence is not evidence that a vendor lacks a capability, and evidence in these snapshots is not proof of complete feature support. No final Full/Partial/None/Unknown support statuses are assigned. The snapshots are intended to inform a later evidence schema and capability assessment, including plan, module, add-on and uncertainty fields.

The project’s five categories are taken from the [comparison PRD](../../PRODUCT_COMPARISON_PRD.md). Category placement here is a research aid, not vendor terminology or an assessment result.

## Source coverage in these pages

“Direct evidence” means the captured page makes a relevant statement. “Related mention” means it mentions an adjacent feature or link without establishing the full capability. “Not established” means this page did not provide evidence; it does not mean the product lacks the capability.

| Vendor | Core analytics | User behaviour | Experimentation | Engagement | Data and integration |
|---|---|---|---|---|---|
| [PostHog](posthog.md) | Direct evidence for events, trends, funnels and retention | Paths/stickiness; replay is related context | Experiments and flags are mentioned in relation to insights | Not established | API, MCP, SDK events and autocapture; export/warehouse not established |
| [Amplitude](amplitude.md) | Direct evidence for four analytics views, metrics and funnels | Feature engagement and segmentation; replay/heatmaps not established | Feature flags within experiments are mentioned | Onboarding analytics only; in-app guidance/surveys not established | Not established by this page |
| [Mixpanel](mixpanel.md) | Direct plan matrix evidence for events, funnels, retention and cohorts | Direct evidence for paths, replay and heatmaps/clickmaps | Direct plan matrix evidence for experiments and flags | In-app guidance/surveys not established | API, warehouse connectors and export/data-pipeline details |
| [Pendo](pendo.md) | Direct evidence for events, reports, funnels and retention | Direct evidence for paths/journeys and replay; heatmaps not established | Not established | Direct evidence for guides, surveys and Orchestrate journeys | Direct evidence for CRM, Data Sync, API and webhooks |

## Provenance and citation convention

Each vendor page records its source title, official URL, access date, capture source ID, original collection time, HTML SHA-256 and block references. Block indexes are **zero-based**, matching array positions in the extracted JSONL. A reference such as `#005 (paragraph; article)` means block index 5 with that extracted type and semantic scope; where useful, group and responsive context are included too.

Capture provenance:

- Original bodies and per-page capture metadata: `~/.local/share/geo-product-source-pilot/run-20261203T172350.371099Z/`
- Validated extracted records: `~/.local/share/geo-product-source-pilot/extraction-run-20261203T175819.688128Z/vendor_page_text.jsonl`

## Snapshots

- [PostHog — Product analytics](posthog.md)
- [Amplitude — Out-of-the-box Product Analytics](amplitude.md)
- [Mixpanel — Pricing](mixpanel.md)
- [Pendo — Take a tour of Pendo](pendo.md)
