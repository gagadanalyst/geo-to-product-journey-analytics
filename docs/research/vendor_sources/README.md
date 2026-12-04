# Vendor product analytics research snapshots

These are **dated research snapshots**, accessed on 2026-12-03. They summarize four captured official pages; they are not live vendor documentation and may no longer describe current products or prices.

The snapshots cover only the captured pages, not each vendor's full product suite. Original HTML response bodies and extracted JSONL remain local under `~/.local/share/geo-product-source-pilot/` and are not committed here. This set uses the validated extraction run `extraction-run-20261203T175819.688128Z`; earlier [pilot notes](../../vendor-source-pilot/README.md) describe a previous text-only stage and were left unchanged.

Evidence is limited to what a source states or links to. A page's silence is not evidence that a vendor lacks a capability, and evidence in these snapshots is not proof of complete feature support. No final Full/Partial/None/Unknown support statuses are assigned. The snapshots are intended to inform a later evidence schema and capability assessment, including plan, module, add-on and uncertainty fields.

The project’s five categories are taken from the [comparison PRD](../../PRODUCT_COMPARISON_PRD.md). Category placement here is a research aid, not vendor terminology or an assessment result.

## Consolidated research starting pages

The following official pages were checked for URL reachability and vendor ownership on **2026-12-03**. These are targeted discovery starting points, not a declaration that their contents have been captured or assessed. Except for the December 3 pages explicitly identified below as historical captures, no new page content was added to the evidence snapshots. A direct URL check is not capability evidence.

| Vendor | Starting pages and URL check |
|---|---|
| PostHog | [Products overview](https://posthog.com/products) — opened at the supplied URL; no redirect observed. [Product Analytics docs](https://posthog.com/docs/product-analytics) — opened at the supplied URL; this is the December 3 historical capture. [Pricing](https://posthog.com/pricing) — opened at the supplied URL; no redirect observed. [Experiments docs](https://posthog.com/docs/experiments) — opened at the supplied URL; no redirect observed. |
| Amplitude | [Documentation index](https://amplitude.com/docs), [Analytics docs](https://amplitude.com/docs/analytics), [Product overview](https://www.amplitude.com/solutions/product), [Pricing](https://www.amplitude.com/pricing), and [Heatmaps docs](https://amplitude.com/docs/heatmaps) — all opened at their supplied URLs; no redirects observed. These checks do not add content to the historical Product Analytics capture. |
| Mixpanel | [Pricing and feature comparison](https://mixpanel.com/pricing/) — opened at the supplied URL and is the December 3 historical capture. [Official docs index](https://docs.mixpanel.com/) — redirects to <https://docs.mixpanel.com/docs/what-is-mixpanel>. The supplied [Data Pipelines product URL](https://mixpanel.com/data-pipelines/) could not be opened by the URL verification tool; its final URL and redirect status are unknown, so it is not treated as verified. The related official [Data Pipelines documentation](https://docs.mixpanel.com/docs/data-pipelines) was independently opened and is listed as a distinct documentation starting point, not as a silent replacement for the unverified product URL. |
| Pendo | [Pricing and plan comparison](https://www.pendo.io/pricing/) and [Product overview](https://www.pendo.io/) — opened at the supplied URLs; no redirects observed. [Official documentation/help centre](https://support.pendo.io/) — redirects to <https://support.pendo.io/hc/en-us>. [Product tour article](https://support.pendo.io/hc/en-us/articles/20826000368411-Take-a-tour-of-Pendo) — opened at the supplied URL and is the December 3 historical capture. |

Reachability checks establish that a URL opens and belongs to the vendor; they do not establish that a page is sufficient for any capability assessment. Keep the captured-page evidence above separate from these starting-page references. Per-page check details are repeated in the corresponding vendor snapshot.

## Shared research and assessment workflow

Use the [shared research and assessment workflow](RESEARCH_AND_ASSESSMENT_WORKFLOW.md) for the common targeted research process, parallel four-vendor work plan, status rules, and one consolidated validation checkpoint. Its scope is 60 assessments (four vendors × 15 capabilities). The earlier starting-page update itself created no capability assessments; the first structured set is described below.

## Assessment artifacts

The first structured assessment set is in [`docs/research/assessments/`](../assessments/), with one JSON file per vendor. Supporting observations are stored in separate vendor JSONL files in [`docs/research/evidence_records/`](../evidence_records/); these records follow the existing evidence schema and do not contain final statuses. The assessments are dated 2026-12-03 and remain research artifacts, not application data or a live comparison feed.

The consolidated set contains 60 vendor-capability rows. Where the local capture did not establish a capability or its product boundary, the assessment uses `Unknown` and records a follow-up question rather than inferring absence. No `None` classification is made from source silence.

### Supplementary capture outcome

On 2026-12-03 local time, the existing robots-aware HTTP probe was used for a targeted set of official pages. The probe could not retrieve `robots.txt` for PostHog, Amplitude or Mixpanel from this environment and therefore skipped those requests. Their existing December 3 historical captures remain the only locally captured evidence used for this assessment set. For Pendo, 11 targeted official pages were captured successfully and one candidate data-export URL returned HTTP 404. The successful Pendo bodies were extracted into `extraction-run-20261204T043244.502459Z`; the raw captures and JSONL remain under `~/.local/share/geo-product-source-pilot/` and are not committed. The failed URL is not cited as evidence.

Browser research on pages that could not be captured locally was treated as a lead for follow-up, not as block-level evidence. Evidence record IDs resolve only to locally captured artifacts. For rows without evidence records, `source_urls` identify reviewed discovery pages and do not support the status or establish that the pages were captured. Pendo packaging questions and uncollected technical detail for the other vendors remain open where marked.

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
