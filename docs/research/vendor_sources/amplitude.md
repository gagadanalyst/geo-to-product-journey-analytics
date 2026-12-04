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

## Gaps and ambiguities

- Clarify whether users on plans below Growth can view/use prebuilt views even though creating/updating views is restricted.
- Inspect dedicated sources for events, funnels beyond the Onboarding view, journeys, session replay, heatmaps, experimentation, flags, guides, surveys, APIs, export, warehouse integrations and plan limits.
- The source describes onboarding analytics; it does not establish product onboarding for a vendor’s end users as defined by the project taxonomy.
