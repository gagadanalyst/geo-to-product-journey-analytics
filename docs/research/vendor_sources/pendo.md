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

## Gaps and ambiguities

- The article is broad and mixes analytics with other named modules. Dedicated product/pricing pages are needed to establish which modules are bundled, separate subscriptions or add-ons.
- It does not establish heatmaps, experimentation/A/B testing, feature flags, detailed API behavior, export limits or plan-specific entitlements.
- The Sentiment add-on’s beta status is time-sensitive and should be rechecked before any later assessment.
- The article describes user journeys in analytics and separately describes Orchestrate journeys; their relationship and product boundary are not fully specified here.
