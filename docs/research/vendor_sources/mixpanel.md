# Mixpanel — Pricing

- **Source title:** Mixpanel Pricing: Find Your Plan & Get Started | Mixpanel
- **Official URL:** <https://mixpanel.com/pricing/>
- **Access date:** 2026-12-03
- **Page update date:** Not stated in the captured page.
- **Capture source ID:** `mixpanel_com_pricing-d60b76cc9738`
- **Original collection time:** 2026-12-03 17:23:52.164776 UTC
- **Original HTML SHA-256:** `5004d395d80e5a663e8f78bf510957c403cf6a8defb134b2e1fe2245a13a857a`

## What this source establishes

This is a pricing and plan-comparison page, not a technical feature manual. It presents Free, Growth and Enterprise plans, a comparison matrix, a volume-based Growth price estimator, and plan/add-on limits. The captured HTML contains desktop/mobile and other responsive copies; identical text can therefore occur multiple times. The references below point to representative blocks, not a count of unique UI presentations.

Evidence references use zero-based block indexes from the validated JSONL. Blocks include `group_id` values `card1` (Free), `card2` (Growth) and `card3` (Enterprise); comparison blocks inherit the same group when their source path is inside the named plan column.

## Capability evidence

### Core analytics

- The page lists event analytics, insights, funnels, retention and flows reports. It describes trends, top user paths, conversion and retention analysis. [#2006 (list item; main); #0315–#0316 (paragraphs; main)]
- It lists custom events and behavioral cohorts; the comparison includes plan-dependent cohort saving. [#2012, #0360–#0363 (list items/paragraphs; main)]

### User behaviour

- The page lists Session Replay, heatmaps/clickmaps and replay views by user, report and event. [#0007–#0008 (list items; main); #2045, #2047, #2051 (list items; main)]
- The comparison identifies replay retention by plan: 30 days for Free and Growth and a 7–360 day range for Enterprise. [#2045 (list item; main)]

### Experimentation

- Experiments and feature flags are listed among plan capabilities; the matrix names multi-variant experiments and feature flags. [#0009–#0010 (list items; main); #2061, #2080 (list items; main)]
- The page shows experiment-user limits and plan-specific flag limits. [#2000–#2001 (list items; main); #0029, #0046, #0049 (paragraphs; main; `card1`/`card2`)]

### Engagement

- In-app guides, product tours and surveys are not established by this pricing page. Do not infer engagement capabilities from analytics, experiments or feature flags.

### Data and integration

- The matrix lists ingestion/export API access, Query API access, data warehouse connectors and Data Pipelines. It says warehouse connector events count toward the event limit; Data Pipelines can export Mixpanel events and user profiles to cloud storage. [#2029, #2031, #2033–#2034 (list items; main)]
- Integration coverage is described broadly (including CDP, DevOps and ETL); this page does not enumerate all connectors or explain their behavior. [#2009 (list item; main)]

## Product, plan, add-on and price restrictions

- **Free (`card1`):** $0/month; up to 1M events/month, 10K session replays/month, up to 1K monthly experiment users, up to 10 active feature flags, and funnels/retention analysis. [#0018–#0033 (paragraphs/headings; main; `card1`); #1961 (list item; main)]
- **Growth (`card2`):** starts at $0/month; up to 20M events/month and 500K session replays/month. The page states 1M events and 20K session replays are included in the base price, with additional usage priced by volume. It lists 5K experiment users included, with higher limits available by purchase, and up to 50 active flags (up to 500 with additional MEU). [#0036–#0049 (paragraphs/headings; main; `card2`); #1962 (list item; main); #2000–#2001 (list items; main)]
- **Enterprise (`card3`):** custom pricing, up to 1T events/month, custom replay/experiment/flag volumes, and a custom data/replay retention policy. [#0058–#0076 (paragraphs; main; `card3`); #1963 (list item; main)]
- **Add-ons:** Group Analytics is shown as an extra-fee add-on for paid plans; Data Pipelines is also an extra-fee add-on for paid plans. Metric Trees is described as a paid Enterprise add-on. [#2019, #2034 (list items; main); #1963 (list item; main)]
- Growth pricing is estimated by event volume and billing period; the page directs users to a slider and states that annual plans can save money. Treat displayed prices as inputs/estimates, not a universal fixed Growth price. [#0091–#0093 (heading/paragraphs; main); #0084 (paragraph; main); #1966–#1994 (list items; main)]

## Related official links

The existing pilot notes list [Session Replay and Heatmaps](https://mixpanel.com/platform/session-replay/) and a [Mixpanel experimentation/feature flags announcement](https://mixpanel.com/blog/mixpanel-experimentation-feature-flags/). The source page itself links to its plan builder and [Startup Program](https://mixpanel.com/startups/) (for example, blocks #0040 and #0090; `link`; main); these are commercial actions rather than technical documentation.

## Consolidated discovery starting pages — checked 2026-12-03

- [Pricing and feature comparison](https://mixpanel.com/pricing/) opened at the supplied URL and is the historical captured page documented above. This check does not add or revise its captured evidence.
- [Official documentation index](https://docs.mixpanel.com/) redirects to <https://docs.mixpanel.com/docs/what-is-mixpanel>. The redirected page is Mixpanel's official “What is Mixpanel?” documentation page.
- The supplied [Data Pipelines product URL](https://mixpanel.com/data-pipelines/) could not be opened by the URL verification tool. Whether it redirects or is currently available could not be established. Do not use this unresolved URL as verified evidence.
- The related official [Data Pipelines documentation](https://docs.mixpanel.com/docs/data-pipelines) opened successfully at that URL and documents the add-on. It is recorded separately; it is not being silently substituted for the unverified product URL.

These are discovery entry points only. The docs root and Data Pipelines documentation have not been added to the historical capture or assessed against the capability catalogue. Listing them does not imply sufficiency for all 15 capabilities.

## Gaps and ambiguities

- The page does not define feature semantics or implementation details; use dedicated technical documentation before making capability claims beyond the plan matrix.
- The pricing estimator varies with event volume and billing period. The capture cannot establish a current universal Growth price or whether every matrix value applies to every configuration.
- The matrix’s “available” entries need careful mapping to the plan columns and responsive variants; repeated text is not independent corroboration.
- The page does not establish in-app guidance, onboarding tours or surveys. It gives limited detail on API behavior, integration connector scope and export constraints.
