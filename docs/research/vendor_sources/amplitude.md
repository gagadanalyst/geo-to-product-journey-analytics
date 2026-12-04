# Amplitude — Out-of-the-box Product Analytics

- **Source title:** Out-of-the-box Product Analytics | Amplitude Docs
- **Official URL:** <https://www.amplitude.com/docs/analytics/product-analytics>
- **Access date:** 2026-12-03
- **Page update date:** Not stated in the captured page.
- **Capture source ID:** `www_amplitude_com_docs_analytics_product-analytics-b3ab52d8e44f`
- **Original collection time:** 2026-12-03 17:23:50.985111 UTC
- **Original HTML SHA-256:** `b41acff8b002c149fbe64d1d50638daf186ebb09c640a70bc6f0c56f809d2a2d`

## What this source establishes

This page documents Amplitude’s out-of-the-box Product Analytics workspace and four views: Product Overview, Onboarding, Feature Engagement and Retention. It describes the metrics and configuration used by those views, plus plan and role limits for creating or updating views. The page is about analytics and configuration; it does not establish end-user onboarding guides or the whole Amplitude product suite.

Evidence references use zero-based block indexes from the validated JSONL.

## Capability evidence

### Core analytics

- The four views provide monitoring for new and active users, conversion, engagement and retention, with shared filters and segmentation controls. [Source `www_amplitude_com_docs_analytics_product-analytics-b3ab52d8e44f`, #005 (paragraph; article)]
- Product Overview includes active/new users, average session duration and new-user retention; the Onboarding view is a conversion funnel based on configured events. [#043–#050 (paragraphs/list items; article)]
- Users can configure event and property breakdowns, including up to three breakdown properties for selected views. [#022–#024 (list items; article)]

### User behaviour

- Feature Engagement compares defined features in a matrix using adoption and average engagement frequency. Features can be defined with tracked/custom events or feature flags that belong to an experiment. [#030 (paragraph; article); #054 (paragraph; article)]
- Session replay, heatmaps and user journey analysis are not established by this page.

### Experimentation

- Feature flags associated with an experiment can be used to define features for the Feature Engagement view. This is a relationship to experiments, not evidence of the scope of Amplitude’s experimentation product or A/B testing behavior. [#030 (paragraph; article)]

### Engagement

- The Onboarding view measures conversion through configured event steps. This establishes onboarding analytics, not in-app guides, walkthroughs, surveys or feedback collection. [#026–#028, #050 (headings/paragraphs; article)]

### Data and integration

- This page does not establish APIs, data export, warehouse connectivity or third-party data integrations. Its event and property configuration describes inputs to these views, not ingestion or integration coverage. [#022–#024 (list items; article)]

## Product, plan and role restrictions

- The page states that the Product Analytics feature supports all Amplitude plans. [#008 (paragraph; article)]
- Views are available on Growth and Enterprise plans; users with Administrator or Manager roles can create and update them. The page does not clearly state which lower-plan users can view or use default views, so do not generalize the edit restriction to every analytics function. [#019–#020 (paragraphs; article)]

## Related official links

**Link in the captured page:** [Amplitude Academy: Out-of-the-box Product Analytics](https://academy.amplitude.com/amplitude-out-of-the-box-product-analytics?utm_source=docs&utm_medium=in-product&utm_campaign=academy-link) — block #004 (`link`; article).

The existing pilot notes also list [Analytics documentation](https://amplitude.com/docs/analytics), [Experiment overview](https://amplitude.com/docs/feature-experiment/overview), [Pricing](https://www.amplitude.com/pricing) and the [documentation home](https://amplitude.com/docs). These were pilot-note references, not links emitted as blocks from this page.

## Consolidated discovery starting pages — checked 2026-12-03

The following official pages opened at the supplied URLs with no redirect observed. None is the historical Product Analytics capture above; this URL check does not add or revise captured evidence:

- [Documentation index](https://amplitude.com/docs)
- [Analytics documentation](https://amplitude.com/docs/analytics)
- [Product overview](https://www.amplitude.com/solutions/product)
- [Pricing](https://www.amplitude.com/pricing)
- [Heatmaps documentation](https://amplitude.com/docs/heatmaps)

These are discovery entry points only. Their listing does not imply that the pages have been newly captured, assessed, or found sufficient for all 15 capabilities.

## Gaps and ambiguities

- Clarify whether users on plans below Growth can view/use prebuilt views even though creating/updating views is restricted.
- Inspect dedicated sources for events, funnels beyond the Onboarding view, journeys, session replay, heatmaps, experimentation, flags, guides, surveys, APIs, export, warehouse integrations and plan limits.
- The source describes onboarding analytics; it does not establish product onboarding for a vendor’s end users as defined by the project taxonomy.

## Supplementary collection — Task 19 (2026-12-04)

The previous supplementary attempt had stopped because robots.txt could not be retrieved. This run used the existing robots-aware `vendor_page_probe.py` workflow and then the existing `extract_vendor_page_text.py` extractor. The capture run ID is `run-20261204T075631.696575Z-amplitude-task19`; raw captures and metadata are in `/home/mrae/.local/share/geo-product-source-pilot/run-20261204T075631.696575Z-amplitude-task19/`. Nineteen pages returned HTTP 200 and one page returned HTTP 404. The successful pages were staged locally as matching body/metadata pairs so the extractor could process the successful captures without changing shared collector code. Extraction run: `extraction-run-20261204T075743.559512Z`; artifact: `/home/mrae/.local/share/geo-product-source-pilot/extraction-run-20261204T075743.559512Z/vendor_page_text.jsonl`; SHA-256: `2f9edbea08e8ae1ffa65ed475d1da11f50b960d8e64c0f6299da5b31391fd5ff`. The extractor declares no version. All block references in the new evidence records use this extraction artifact.

| Official page | Capture outcome | Original HTML SHA-256 | Extracted blocks | Capability coverage |
|---|---:|---|---:|---|
| [Understand and use the Journeys visualizations](https://amplitude.com/docs/analytics/charts/journeys/journeys-understand-visualizations) | HTTP 200 | `aecf73539df5c0f5124524631a8f03b15f656225c2f1cf17591651816d5be86b` | 54 | User paths, Pathfinder/Journey Map, drop-offs and event-path cohorts |
| [Understand Session Replay](https://amplitude.com/docs/session-replay/overview) | HTTP 200 | `63e1148130081499efa6cb106f11cba9505143c7e4c79c3392837aa26d2b9c87` | 21 | Recording/playback, timelines, analysis, SDK setup |
| [Manage replay retention and deletion](https://amplitude.com/docs/session-replay/replay-data-lifecycle) | HTTP 200 | `79b21abcba4ba5216d3cdd25b66c6ade7d439e496c6cef2b0c53a05fb2ef1160` | 28 | Retention, extra retention, platform distinctions and deletion |
| [Manage privacy settings for Session Replay](https://amplitude.com/docs/session-replay/manage-privacy-settings-for-session-replay) | HTTP 200 | `fa65c6a0d7b1bb4657f99a1d643e1a807d53b69bd3811e9a01777b3a978c5a13` | 48 | Masking, blocking, PII handling and limitations |
| [Heatmaps vs. Session Replay](https://amplitude.com/docs/heatmaps/heatmaps-vs-session-replay) | HTTP 200 | `e3512a7a1134703bd65d1e8c0c4d34a12ee9b37c3b0134034be9710fa7d6d6cf` | 56 | Click, selector and scroll maps; Replay dependency and thresholds |
| [Experiment overview](https://amplitude.com/docs/feature-experiment/overview) | HTTP 200 | `fd3eba541c018485d565b86241566f3ca69a09bb5544bb3d8de8dfdcbdfb5665` | 54 | Experiment product boundary and experimentation workflow |
| [Experiment Quick Start](https://amplitude.com/docs/feature-experiment/experiment-quick-start) | HTTP 200 | `2504cb728ff189aed738a3152959761c21dc855133d91783aec959e922f92fcf` | 273 | Flags, variants, allocation, metrics, analysis and web experiments |
| [Cohort Targeting](https://amplitude.com/docs/feature-experiment/cohort-targeting) | HTTP 200 | `0cec1095f243bc38b8256ffd63f066f1c3795e535ec71f51553f655caaa88140` | 57 | Experiment targeting and plan/feature conditions |
| [Data model](https://amplitude.com/docs/feature-experiment/data-model) | HTTP 200 | `88e8c0c17dec610fc56bbe42e44b298a0fde2ab48109024676945c51e16e7419` | 99 | Flag versus experiment behavior, evaluation and add-on details |
| [Guides overview](https://amplitude.com/docs/guides-and-surveys/guide-overview) | HTTP 200 | `2b5372a6008574f5bc81df139ae2b24bbaa3cb721b5c53d78aed999a49ddc0a9` | 25 | Native in-product tours, walkthroughs, tooltips and guide formats |
| [Analyze a Survey](https://amplitude.com/docs/guides-and-surveys/analyze-a-survey) | HTTP 200 | `87fc4d1813c027523eb6d40adccb6f93fff33b80754a2e78c852f62f768bce8c` | 49 | Survey insights, individual responses and CSV export |
| [Setup and Targeting](https://amplitude.com/docs/guides-and-surveys/setup-and-target) | HTTP 200 | `fe98a5afd45c783a232cdea83fc4763f63fcd5d10d0ed05d8949c2a5c5693ae0` | 248 | Guide/survey audience, rollout, triggers, page/element conditions and limits |
| [Analytics API index](https://amplitude.com/docs/apis/analytics) | HTTP 404 | No body captured | — | Inaccessible; not cited as evidence |
| [Dashboard REST API](https://amplitude.com/docs/apis/analytics/dashboard-rest) | HTTP 200 | `1cc85e73a8fd6f277ab74a125b0844252841ae0574e500e8dee1f6aca88dbcfd` | 733 | Analytics read API, authentication and request limits |
| [Export API](https://amplitude.com/docs/apis/analytics/export) | HTTP 200 | `ca6a50ef4724e8ff096b7bf83e04ffc4a91a95da2d280c0c7c82e0dceda9c128` | 99 | Raw event export, ZIP/JSON format, authentication and limits |
| [Behavioral Cohorts API](https://amplitude.com/docs/apis/analytics/behavioral-cohorts) | HTTP 200 | `c1c93a78228afa2c88b3a8f8e92552bac2ce50600899f8901427064a6c3e757d` | 231 | Cohort read/export/upload/update operations and constraints |
| [Snowflake Data Import](https://amplitude.com/docs/data/source-catalog/snowflake) | HTTP 200 | `c5dcf89a9e0f543f13c5da7bc2fe58e805751b8bb5b6d0b3464571acc078d79c` | 310 | Inbound warehouse imports, sync types and schedules |
| [Snowflake destination](https://amplitude.com/docs/data/destination-catalog/snowflake) | HTTP 200 | `25401e758dbb4f3eef74c84f165768757c629956e9a0ec3911ed95ce1a6b521a` | 366 | Recurring/historical outbound event and ID export; Enterprise Express mode |
| [Destination catalog](https://amplitude.com/docs/data/destination-catalog) | HTTP 200 | `43440574af88ec34256614782acbe2b898ea96f19ca8c785d3a86f56d27daa70` | 141 | Named outbound destinations and integration scope |
| [Segment source](https://amplitude.com/docs/data/source-catalog/segment) | HTTP 200 | `5e1c51869736a355838e3205bb6bffa0a33f29c52784298adafaa726c395688a` | 87 | Inbound Segment-to-Amplitude event forwarding; external partner boundary |

The collected pages support all eleven previously Unknown capabilities. The evidence separates Amplitude Analytics, Amplitude Experiment, Guides and Surveys, Amplitude Data sources/destinations, and the third-party Segment integration. Plan limits, replay retention and required instrumentation are recorded separately from capability status. The 404 for the general Analytics API index does not prevent assessment because dedicated Analytics API documentation was captured.
