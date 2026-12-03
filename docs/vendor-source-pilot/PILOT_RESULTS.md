# Vendor source discovery pilot — results

**Date:** 2026-12-03  
**Vendors:** PostHog, Amplitude, Mixpanel, Pendo  
**Method:** Official vendor pages discovered and inspected through indexed page text and page extraction. This was a content-discovery pilot, not a full HTTP/HTML collector execution.

## Executive result

**Outcome: PASS for source-content feasibility; NOT YET TESTED for raw HTML collection and scheduled automation.**

All four vendors expose official product or help documentation with useful information for the agreed capability taxonomy. Pricing pages and support documentation also expose plan and dependency information. A small source set appears sufficient to begin structured extraction, but no final support matrix should be published from this pilot alone.

## Coverage by vendor

| Vendor | Pages inspected | Information found | Follow-up required |
|---|---|---|---|
| PostHog | Product Analytics documentation | Events, funnels, retention, paths, API access, autocapture, identity/person properties; links to session replay, flags and experiments | Inspect dedicated pages for session replay, flags, surveys, heatmaps, integrations/warehouse and plan-specific limits |
| Amplitude | Out-of-the-box Product Analytics documentation | Product overview, onboarding funnel, feature engagement, retention, segmentation controls and plan availability | Inspect dedicated docs for events, funnels, journeys, session replay, feature flags, guides/surveys, integrations and pricing |
| Mixpanel | Pricing page | Plan matrix lists analytics, funnels, retention, session replay, heatmaps, experiments and feature flags, including usage limits and plan differences | Inspect technical documentation for exact definitions, APIs, export/warehouse and third-party integration details; verify dynamically rendered pricing values |
| Pendo | Help Center “Take a tour of Pendo” | Analytics, journeys, paths, funnels, feature adoption, in-app guides, surveys, session replay, integrations and warehouse/Data Sync | Inspect dedicated technical pages for event tracking, APIs, export, warehouse, heatmaps and precise plan dependencies |

## Capability coverage assessment

Legend: **Strong** = inspected page explicitly discusses the topic; **Partial** = related information or link exists but needs a dedicated source; **Not assessed** = pilot did not establish support or absence.

| Capability | PostHog | Amplitude | Mixpanel | Pendo |
|---|---|---|---|---|
| Event analytics | Strong | Partial | Strong | Strong |
| Funnels | Strong | Strong | Strong | Strong |
| Retention | Strong | Strong | Strong | Strong |
| User segmentation | Strong | Strong | Partial | Strong |
| User journeys | Strong (paths) | Partial | Partial | Strong |
| Session replay | Partial (linked docs) | Partial (referenced in related guides) | Strong | Strong |
| Heatmaps | Not assessed | Not assessed | Strong | Not assessed |
| A/B testing | Strong (experiments) | Strong (Experiment docs linked separately) | Strong | Not assessed |
| Feature flags | Partial (linked docs) | Partial (feature flags referenced) | Strong | Not assessed |
| In-app guidance and onboarding | Not assessed | Partial (onboarding analytics, not necessarily guidance) | Not assessed | Strong |
| Surveys and feedback | Partial (product links to surveys) | Partial (pricing references guides/surveys) | Not assessed | Strong |
| APIs | Strong | Not assessed | Not assessed | Partial |
| Data export | Partial | Partial | Not assessed | Strong (Data Sync/warehouse) |
| Data warehouse integration | Partial | Partial | Not assessed | Strong |
| Third-party data integration | Partial | Partial | Partial | Strong |

This table describes only what the inspected page set surfaced. **Not assessed does not mean None**, and Strong/Partial here are source-coverage descriptors, not final product support classifications.

## What the test demonstrates

1. Vendor-owned documentation is a viable primary evidence source.
2. Product documentation is useful for capability definitions and technical behaviour.
3. Pricing pages are essential because feature access, usage limits, add-ons and plan dependencies can materially change comparisons.
4. Some product families span multiple modules. The collector must distinguish native analytics capabilities from separately packaged products or add-ons.
5. Pendo's help-centre overview is unusually broad; Mixpanel's pricing page exposes a detailed plan matrix. These are useful starting sources but cannot replace dedicated documentation.
6. A small number of broad pages can seed source discovery, but reliable assessments require targeted pages for individual capabilities and pricing dependencies.

## Automation feasibility and limitations

- Page text extraction appears feasible from the pages inspected.
- The pilot did not test raw HTTP requests, HTML response capture, JavaScript-rendered DOM, redirects, rate limits, robots rules, or terms of use.
- The current retrieval environment returned extracted page text, not the original HTML response body. No raw HTML files are included in this pilot.
- Pricing pages may be dynamic and should be checked for content completeness before extracting values.
- Automated tests can check retrieval success, content presence, extraction completeness, evidence URLs, allowed classifications and unexpected changes.
- Human exception review remains appropriate for ambiguous product boundaries, plan dependencies, conflicting claims and significant changes.

## Recommended next step

Create a small local collector proof of concept for a limited set of official URLs. It should:
1. Fetch pages using ordinary HTTP first.
2. Record URL, title, timestamp, status, content type, method and content hash.
3. Save original HTML locally in the private raw archive if permitted.
4. Extract visible text and run basic content/field checks.
5. Flag pages where ordinary HTTP is insufficient; use browser rendering only for those pages.
6. Compare a second capture to verify change detection.

Do not start full monthly automation or publish final capability statuses until this proof of concept has verified raw capture, extraction quality and source coverage.

## Source records

- [PostHog — Product analytics](pages/posthog-product-analytics.md)
- [Amplitude — Out-of-the-box Product Analytics](pages/amplitude-product-analytics.md)
- [Mixpanel — Pricing](pages/mixpanel-pricing.md)
- [Pendo — Take a tour of Pendo](pages/pendo-help-tour.md)
