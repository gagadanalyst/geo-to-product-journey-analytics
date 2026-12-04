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

## Gaps and ambiguities

- Dedicated sources are needed to establish replay, feature-flag and experimentation behavior, packaging and plan access.
- The page does not establish heatmaps, in-app guidance, surveys, export or warehouse integration.
- The API statement concerns insights and analytics queries; broader API coverage is not established.
- Autocapture is described for pageviews, clicks and form submissions, but its platform, configuration and limits are not specified here.
