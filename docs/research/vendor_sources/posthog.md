# PostHog — Product analytics

- **Source title:** Product analytics - Docs - PostHog
- **Official URL:** <https://posthog.com/docs/product-analytics>
- **Access date:** 2026-12-03
- **Page update date:** Not stated in the captured page.
- **Capture source ID:** `posthog_com_docs_product-analytics-f725afa2f475`
- **Original collection time:** 2026-12-03 17:23:50.371258 UTC
- **Original HTML SHA-256:** `ad5b5d83975a57837dc81becd1af2e71ba1daaa35ba81b4160ef1ff7df4ace7a`

## What this source establishes

This documentation page describes PostHog Product Analytics as event-based analysis for adoption, conversion and retention. It names trends, funnels, paths, stickiness and lifecycle insights, and describes shared event, person and property data. It also explains using the web app, MCP or API and links to documentation for event capture, autocapture and identity.

Evidence references below use zero-based block indexes from the validated JSONL. Context is shown after each index.

## Capability evidence

### Core analytics

- Product Analytics uses captured events to explore adoption, conversion and retention with trends, funnels, paths, stickiness and lifecycle insights; insights can be saved, shared and monitored with alerts. [Source `posthog_com_docs_product-analytics-f725afa2f475`, #001 (paragraph; article)]
- The page describes custom events from SDKs and autocapture for pageviews, clicks and form submissions. [#018 (paragraph; article); #021 (paragraph; article)]

### User behaviour

- Paths and stickiness are named analysis types. The page also says a user can inspect related session replays when investigating an insight and identify which feature flags users saw. This is contextual linkage, not a detailed description of replay or flag functionality. [#001–#002 (paragraphs; article)]
- Anonymous and logged-in activity can be linked to one person; person and group properties are described as analysis dimensions. [#024 (paragraph; article); #027 (paragraph; article)]

### Experimentation

- The page mentions measuring experiment results and seeing feature flags associated with users in the context of an insight. It does not describe experiment design, assignment, statistical analysis or a complete A/B testing workflow. [#002 (paragraph; article)]

### Engagement

- In-app guidance, product tours and surveys are not established by this page. Autocapture and analytics actions should not be treated as evidence of those capabilities.

### Data and integration

- The page describes querying through an MCP client and using the API to create/read insights and run analytics queries. [#005 (paragraph; article); #013 (paragraph; article)]
- It describes custom events from any SDK, autocapture, identity linking and person/group properties. [#018, #021, #024, #027 (paragraphs; article)]
- Data export, warehouse connectivity and third-party data integration are not established by this source.

## Product, plan and subscription restrictions

No plan entitlements, usage limits or subscription restrictions are stated on this page. The references to session replay, feature flags and experiments do not establish whether these are included in Product Analytics, separately packaged, or subject to plan restrictions.

## Related official links

**Links present in the captured page:**

- [Web app surface](https://posthog.com/docs/product-analytics/surfaces/web-app) — block #008 (`link`; article).
- [MCP surface](https://posthog.com/docs/product-analytics/surfaces/mcp) — block #011 (`link`; article).
- [API surface](https://posthog.com/docs/product-analytics/surfaces/api) — block #014 (`link`; article).
- [Capture events](https://posthog.com/docs/product-analytics/capture-events) — block #019 (`link`; article).
- [Autocapture](https://posthog.com/docs/product-analytics/autocapture) — block #022 (`link`; article).
- [Identify users](https://posthog.com/docs/product-analytics/identify) — block #025 (`link`; article).
- [Person properties](https://posthog.com/docs/product-analytics/person-properties) — block #028 (`link`; article).

These relative paths are on `posthog.com`. The existing pilot notes also list [Experiments](https://posthog.com/docs/experiments), [Funnels](https://posthog.com/docs/product-analytics/funnels), [Product Analytics pricing](https://posthog.com/product-analytics/pricing), [general pricing](https://posthog.com/pricing) and the [documentation index](https://posthog.com/docs); those links were not emitted as standalone links in this extracted page.

## Consolidated discovery starting pages — checked 2026-12-03

These official starting pages opened at the supplied URLs with no redirect observed:

- [Products overview](https://posthog.com/products) — not part of the historical capture.
- [Product Analytics documentation](https://posthog.com/docs/product-analytics) — the historical captured page documented above; this URL check does not add or revise its captured evidence.
- [Pricing](https://posthog.com/pricing) — not part of the historical capture.
- [Experiments documentation](https://posthog.com/docs/experiments) — not part of the historical capture.

These are discovery entry points only. Their listing does not imply that the pages have been newly captured, assessed, or found sufficient for all 15 capabilities.

## Gaps and ambiguities

- Dedicated sources are needed to establish replay, feature-flag and experimentation behavior, packaging and plan access.
- The page does not establish heatmaps, in-app guidance, surveys, export or warehouse integration.
- The API statement concerns insights and analytics queries; broader API coverage is not established.
- Autocapture is described for pageviews, clicks and form submissions, but its platform, configuration and limits are not specified here.

## Supplementary source collection — Task 18 (2026-12-04)

One supplementary collection pass was prepared for the eleven official URLs in Task 18. The first URL, <https://posthog.com/blog/how-to-do-user-segmentation>, was attempted in capture run `run-20261204T071219.294678Z-posthog-task18`. At `2026-12-04T07:12:19.294786+00:00`, the robots-aware probe stopped before requesting the page body because robots.txt retrieval failed with `<urlopen error [Errno -3] Temporary failure in name resolution>`. HTTP status, final URL, response size and HTML hash are therefore unavailable. No page was captured and no extraction run was created. Per the collection rule, the remaining ten supplied URLs were not attempted. The failure is not capability evidence; existing Unknown assessments remain unchanged. The capture metadata is retained outside Git at `/tmp/geo-product-source-pilot/run-20261204T071219.294678Z-posthog-task18/01-posthog-01.json`.

Task 18 source leads not collected after the required stop:

- <https://posthog.com/docs/session-replay>
- <https://posthog.com/session-replay>
- <https://posthog.com/heatmaps>
- <https://posthog.com/experiments>
- <https://posthog.com/feature-flags>
- <https://posthog.com/surveys>
- <https://posthog.com/docs/ai-observability/collect-user-feedback>
- <https://posthog.com/docs/data-pipelines/destinations>
- <https://posthog.com/warehouse>
- <https://posthog.com/docs/data>

The user-provided AI-generated guidance/onboarding answer was treated only as a discovery lead and was not used as evidence.


## Supplementary official captures — Task 18 resumed (2026-12-04)

The resumed collection used `collector/src/vendor_page_probe.py`'s existing `capture_page(url, run_dir)` function with the default user agent and per-URL robots check. All eleven supplied URLs returned HTTP 200 and were captured. Raw bodies and metadata are outside Git in `/home/mrae/.local/share/geo-product-source-pilot/run-20261204T073400.370693Z-posthog-task18-resume/` (`run-20261204T073400.370693Z-posthog-task18-resume`). They were extracted with `python collector/src/extract_vendor_page_text.py <capture-run-directory>` to `extraction-run-20261204T073414.545406Z/vendor_page_text.jsonl` (11 source records; SHA-256 `18feaadbe3bdec28b25252a70ecb30954265a9e6004413af61432f22c0dc3353`). The extractor's declared version is null. The extraction output and original capture metadata are retained outside Git.

| Source ID | Captured source | Captured at UTC | HTTP | Body bytes | Original HTML SHA-256 | Blocks |
|---|---|---|---:|---:|---|---:|
| `posthog_com_blog_how-to-do-user-segmentation-05aecda48df3` | [What is user segmentation? - PostHog](https://posthog.com/blog/how-to-do-user-segmentation) | 2026-12-04T07:34:00.370854+00:00 | 200 | 1452988 | af88799c0190be89e9a4e6ebd68e607732fd330e890e60d0673a43c55315f7fb | 65 |
| `posthog_com_docs_session-replay-fe42aa535226` | [Session Replay - Docs - PostHog](https://posthog.com/docs/session-replay) | 2026-12-04T07:34:00.815035+00:00 | 200 | 1467217 | 2887acb9e316faafe7dafb1d79be308e25426235e1fe71b16eaf0844ba04f60f | 57 |
| `posthog_com_session-replay-1b6716dd531c` | [Session Replay – Record and watch user sessions | PostHog](https://posthog.com/session-replay) | 2026-12-04T07:34:01.056764+00:00 | 200 | 1670594 | 34277e5c7d1f70c39d83347f141e8460bc97622ef215e6411eab366ff341662f | 165 |
| `posthog_com_heatmaps-4e0942a3f528` | [Heatmaps - PostHog](https://posthog.com/heatmaps) | 2026-12-04T07:34:01.308316+00:00 | 200 | 1449235 | 47453daca9f30d81b43d7a3592be254070c840f9569b43bee19184e5f6d349dd | 28 |
| `posthog_com_experiments-02dc63ba1a98` | [Experiments – Run tests and validate ideas with PostHog](https://posthog.com/experiments) | 2026-12-04T07:34:01.732562+00:00 | 200 | 1683501 | b0c9aa93a8a768aa904ca0f77aa878a079780db889de50c937a4bf1efc313c69 | 193 |
| `posthog_com_feature-flags-c65ee6bcf397` | [Feature Flags – Ship safely and control rollouts with PostHog](https://posthog.com/feature-flags) | 2026-12-04T07:34:02.268254+00:00 | 200 | 1665469 | d0be25ba72b238d6ad484c3ed8e199dd9f08754adc78e0d754c91ac4e3b1728c | 174 |
| `posthog_com_surveys-2a164bc02453` | [Surveys – Collect product feedback with PostHog](https://posthog.com/surveys) | 2026-12-04T07:34:02.526314+00:00 | 200 | 1623880 | 1257723bdcd7e6e83715811adba060478d70cbfb378d221602262ec29216a7fe | 161 |
| `posthog_com_docs_ai-observability_collect-user-feedback-3820eac4f415` | [Collecting user feedback - Docs - PostHog](https://posthog.com/docs/ai-observability/collect-user-feedback) | 2026-12-04T07:34:02.813663+00:00 | 200 | 1627190 | 03bfe88d2151bc244ccab6f5294420f33664ef4935d6602ff666932c4ab25b89 | 104 |
| `posthog_com_docs_data-pipelines_destinations-f6673b33e870` | [Realtime analytics data exports - Docs - PostHog](https://posthog.com/docs/data-pipelines/destinations) | 2026-12-04T07:34:03.188347+00:00 | 200 | 1494161 | 10af7630a02a2133db88533ecd448aaf4dcc69d47b2b1f8113239bcf36d7d87b | 34 |
| `posthog_com_warehouse-a00a54c132f7` | [Warehouse – All your data, one warehouse](https://posthog.com/warehouse) | 2026-12-04T07:34:03.425676+00:00 | 200 | 1553731 | 6b01e733cc022fe2f070eecfca45d6848702d87058d1fd2507362c707f0c75e9 | 100 |
| `posthog_com_docs_data-b50999ec47eb` | [Data management - Docs - PostHog](https://posthog.com/docs/data) | 2026-12-04T07:34:03.676327+00:00 | 200 | 1461672 | 04ecfa49a37418b2fa84a8557d9d544ac51860cf5906c65e1e5994c23eabd6b7 | 35 |

**Capability relevance:** The segmentation article describes exploring segmented users with Product Analytics tools, but does not specify reusable cohort creation. Session Replay documentation details recording, replay, supported web/mobile SDKs, timelines and privacy controls. The Heatmaps page describes click, movement, scroll and frustration maps and their capture prerequisites. Experiments covers test types, targeting, metrics, variants and statistical engines. Feature Flags covers boolean/multivariate flags, targeting, rollout, SDK/API evaluation and kill switches. Surveys covers in-product/API delivery, question types, targeting and response analysis; AI Observability feedback is a distinct beta integration with Surveys. Data Pipelines destinations describes outbound realtime exports. Warehouse describes external sources syncing into PostHog's own beta Warehouse; it does not establish a connection to external data warehouses. The captured source set does not establish native product tours or contextual guidance.
# Task 20 directionality research leads (not captured in the current evidence set)

These official pages were supplied as leads for distinguishing PostHog's internal Warehouse from integration with external warehouses. They were not recaptured for Task 20, and no directional claim below treats these URLs as captured evidence:

- https://posthog.com/docs/data-warehouse/warehouse
- https://posthog.com/docs/data-pipelines/destinations/elt-destinations

The existing captured Warehouse page describes external sources syncing into PostHog's own beta Warehouse. It does not establish import from or export to an external data warehouse. The existing directional assessment therefore retains Unknown for both external-warehouse directions; the beta/access note remains contextual rather than a Partial status.
