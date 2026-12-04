# Pendo — Take a tour of Pendo

- **Source title:** Take a tour of Pendo – Pendo Help Center
- **Official URL:** <https://support.pendo.io/hc/en-us/articles/20826000368411-Take-a-tour-of-Pendo>
- **Access date:** 2026-12-03
- **Page update date:** 2026-10-05 (shown on the page; time shown as 11:45).
- **Capture source ID:** `support_pendo_io_hc_en-us_articles_20826000368411-Take-a-tour-of-Pendo-2bd9c945455e`
- **Original collection time:** 2026-12-03 17:23:53.142049 UTC
- **Original HTML SHA-256:** `e1d644bb0a9c61cd701b7b86139bbc3686329a2c2b8a2fb41f4050545007eb1a`

## What this source establishes

This Help Center article is a broad tour of Pendo’s interface and named modules, not a focused product analytics specification. It describes analytics and data objects alongside Replay, Listen, Guides, Orchestrate, Roadmaps, integrations and settings. Module names are retained because the page uses them, but their packaging boundaries are not fully explained.

Evidence references use zero-based block indexes from the validated JSONL. All cited blocks have `article` scope; the extracted page excludes the unrelated Help Center chrome.

## Capability evidence

### Core analytics

- The article describes custom reports, core events, retention/Data Explorer reports and reporting across visitors, accounts and segments. [Source `support_pendo_io_hc_en-us_articles_20826000368411-Take-a-tour-of-Pendo-2bd9c945455e`, #005 (list item; article); #061 (list item; article)]
- Pages, Features, Track Events and Product Areas are described as data types. Track Events are custom events sent through an API; the page says Pages and Features can be analyzed retroactively from installation. [#042–#047 (paragraphs/list items; article)]

### User behaviour

- Analytics includes paths, funnels, workflows and journeys for completion, friction and drop-off analysis. Segments can be defined using metadata and product usage. [#057, #060 (list items; article)]
- Replay is described as video playback of interactions, including cursor movement, scrolling, clicks and form inputs; clips can be saved and grouped into playlists. [#064, #066–#068 (paragraph/list items; article)]
- Heatmaps are not established by this article.

### Experimentation

- A/B testing, controlled experiments and feature flags are not established by this source. The word “ideas” in Listen does not establish experimentation functionality.

### Engagement

- Guides are described as in-app messages for feature announcements, task walkthroughs, polls and onboarding. The Resource Center can contain guides and onboarding modules. [#079–#083 (paragraph/list items; article)]
- The article describes NPS surveys. It states that subscriptions with the Sentiment add-on (then marked beta) see Sentiment instead of NPS and gain PMF and CSAT survey tools. [#075–#077 (heading/paragraphs; article)]
- Orchestrate combines guides and emails into targeted journeys, with segments, goals, sequencing and performance monitoring. [#085–#089 (paragraph/list items; article)]

### Data and integration

- The article names Salesforce and HubSpot CRM integration, Pendo Data Sync to cloud storage/data lakes/warehouses/BI tools, and custom integrations using the Pendo API and webhooks. [#123–#129 (paragraph/list items; article)]
- Track Events are sent through an API; the article also describes sending data in bulk through Data Sync. [#045 (list item; article); #125 (list item; article)]

## Product, plan and subscription restrictions

- The **Sentiment add-on**, described as currently in beta at the page’s update date, changes the NPS section and adds PMF/CSAT surveys. The page does not give a price or say which plans qualify. [#077 (paragraph; article)]
- Replay clips are stated to be retained for up to one year. [#066 (list item; article)]
- Resource Center modules vary by usage and account type. This is a stated variability, not a complete entitlement matrix. [#040 (paragraph; article)]
- Organization settings depend on enablement by Pendo and organization-admin permissions; subscription settings are limited to subscription admins. These are settings permissions, not stated restrictions on the analytics capabilities above. [#101–#105 (paragraphs; article)]
- No broader plan-by-plan feature entitlement is established by this article.

## Related official links

The existing pilot notes list [Pendo pricing](https://www.pendo.io/pricing/), [Product Analytics](https://www.pendo.io/product/analytics/), [Paths documentation](https://support.pendo.io/hc/en-us/articles/360049997812-Paths), [Funnel documentation](https://support.pendo.io/hc/en-us/articles/360031863292-Funnels) and [Reporting overview](https://support.pendo.io/hc/en-us/articles/22172817933595-Understand-user-behavior-with-reports). These references were recorded in the pilot notes; this extraction did not surface their destination URLs as standalone link blocks.

## Consolidated discovery starting pages — checked 2026-12-03

- [Pricing and plan comparison](https://www.pendo.io/pricing/) opened at the supplied URL with no redirect observed; it is not part of the historical capture.
- [Product overview](https://www.pendo.io/) opened at the supplied URL with no redirect observed; it is not part of the historical capture.
- [Official documentation/help centre](https://support.pendo.io/) redirects to <https://support.pendo.io/hc/en-us>; neither page is part of the historical article capture.
- [Product tour article](https://support.pendo.io/hc/en-us/articles/20826000368411-Take-a-tour-of-Pendo) opened at the supplied URL with no redirect observed and is the historical captured page documented above. This URL check does not add or revise its captured evidence.

These are discovery entry points only. Their listing does not imply that the pages have been newly captured, assessed, or found sufficient for all 15 capabilities.

## Gaps and ambiguities

- The article is broad and mixes analytics with other named modules. Dedicated product/pricing pages are needed to establish which modules are bundled, separate subscriptions or add-ons.
- It does not establish heatmaps, experimentation/A/B testing, feature flags, detailed API behavior, export limits or plan-specific entitlements.
- The Sentiment add-on’s beta status is time-sensitive and should be rechecked before any later assessment.
- The article describes user journeys in analytics and separately describes Orchestrate journeys; their relationship and product boundary are not fully specified here.

## Supplementary collection — Task 19 (2026-12-04)

The remaining `feature_flags` Unknown was reassessed after Phase A for Amplitude was completed. The existing robots-aware collector was run against the official Pendo pages below; all four returned HTTP 200. Capture run ID: `run-20261204T080203.222881Z-pendo-task19`; raw bodies and collector-returned metadata are stored locally at `/home/mrae/.local/share/geo-product-source-pilot/run-20261204T080203.222881Z-pendo-task19/`. The helper `capture_page` returns metadata to the caller rather than writing JSON metadata files, so those returned records were persisted beside the captured bodies (body lengths and hashes checked) before invoking the existing extractor. Extraction run ID: `extraction-run-20261204T080257.167735Z`; artifact: `/home/mrae/.local/share/geo-product-source-pilot/extraction-run-20261204T080257.167735Z/vendor_page_text.jsonl`; SHA-256: `c5d020aefd8d30a8693e294883c250497a2e9c29056cee470069c970b1f5fd65`. The extractor declares no version.

| Official page | Capture outcome | Original HTML SHA-256 | Extracted blocks | Relevance |
|---|---:|---|---:|---|
| [Optimizely Full Stack: Use Pendo Segments in Feature Flags and Experimentation](https://support.pendo.io/hc/en-us/articles/360043325411-Optimizely-Full-Stack-Use-Pendo-Segments-in-Feature-Flags-and-Experimentation) | HTTP 200 | `1ff0d9a1a8ac7ecf8810f0c48ff70f1cc3c60c688c89d1b950400727974f3034` | 25 | Pendo provides segments/reports; Optimizely evaluates the audience and manages the experiment and flag rollout. Existing record preserved; the recapture was not duplicated as evidence. |
| [Pendo MCP tools for AI agents](https://support.pendo.io/hc/en-us/articles/42476316360731-Pendo-MCP-tools-for-AI-agents) | HTTP 200 | `48efaed6713805544d1ef926f3db3a0e0e9123425ca460560d55eb9b26ca4ef3` | 704 | Says segments backing flags must be managed through feature-flag tools, but does not describe the tools or flag lifecycle. |
| [Introducing Novus: The product agent](https://www.pendo.io/pendo-blog/introducing-novus/) | HTTP 200 | `ab1650a7c826c67da70190a1030fb9a9422a8b13efac398fd2bba353e59c4d64` | 66 | Describes Novus setting up a flag with compound rollout segments, followed by human review/approval. |
| [Optimizely integration](https://www.pendo.io/integrations/optimizely/) | HTTP 200 | `52caaecb14ebb53269f353eb1efae928cb7b20831db8f904a395855963700467` | 17 | Official integration page assigns data-out direction and states Optimizely handles feature flag rollout; captured as product-boundary corroboration. |

The assessment changes from Unknown to Partial because the Novus source establishes first-party flag setup with staged audience rollout. The available documentation still does not establish native runtime evaluation, SDK/API delivery, disabling/kill switch or rollback, so those remain open questions. Pendo's Optimizely integration is kept separate from native functionality: Pendo supplies audience data, while Optimizely evaluates and controls its flags. The MCP article's reference to feature-flag tools is recorded as ambiguous context, not as proof of their capabilities.
