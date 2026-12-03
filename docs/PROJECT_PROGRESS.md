# Project Progress and Restart Notes

> Operational handover record. Update after each meaningful task so work can resume after an interruption or in a new conversation.

## Current status

- **Project:** GEO-to-Product Journey Analytics
- **Current phase:** Phase 1 — product requirements and data/source contracts.
- **Status:** Project planning and repository scaffold are in place. Product comparison requirements are documented in `docs/PRODUCT_COMPARISON_PRD.md`. Initial vendor source-discovery pilot is recorded under `docs/vendor-source-pilot/`.
- **Latest task:** 2026-12-03 — reviewed official vendor source pages for PostHog, Amplitude, Mixpanel and Pendo; created comparison PRD and pilot evidence records.
- **Implementation status:** Website, recurring collector, extraction pipeline, DuckDB/dbt implementation and monthly automation have not started.
- **Raw HTML status:** Not captured in this pilot. The available page retrieval returned extracted text, not original HTTP response bodies. A local HTTP/HTML capture proof of concept remains open.
- **Time tracking:** Record actual hours; do not infer from commit dates.

## Completed

- [x] Agreed the MVP purpose, scope and success criteria.
- [x] Locked initial toolchain: Astro + JavaScript, GitHub Pages, Codex CLI with manual review, GA4, Gemini API, Python, JSONL, DuckDB, dbt Core + dbt-duckdb.
- [x] Deferred BigQuery and a separate dashboard.
- [x] Agreed component-level repository structure.
- [x] Created project goals, execution plan and development specification.
- [x] Agreed four comparison platforms: PostHog, Amplitude, Mixpanel and Pendo.
- [x] Agreed five comparison categories and capability taxonomy, including Core/Advanced editorial groupings.
- [x] Agreed support statuses: Full, Partial, None and Unknown; Unknown is not None.
- [x] Agreed no numerical scoring, weighted ranking or generic winner.
- [x] Agreed concise, consistent vendor profile structure and evidence-backed methodology.
- [x] Agreed simple automated monthly collection/testing with exception review for ambiguous or suspicious changes.
- [x] Created `docs/PRODUCT_COMPARISON_PRD.md`.
- [x] Ran an initial official-source content discovery pilot for all four vendors.
- [x] Recorded page-level source notes and coverage assessment under `docs/vendor-source-pilot/`.

## Vendor source pilot — 2026-12-03

**Result:** PASS for source-content feasibility; NOT YET TESTED for raw HTML capture or scheduled automation.

The inspected official pages surfaced useful information for the agreed comparison:
- PostHog product analytics docs: events, funnels, retention, paths and API access; related docs for experiments and other products.
- Amplitude product analytics docs: onboarding, feature engagement, retention, segmentation and plan distinctions.
- Mixpanel pricing: broad analytics, replay, heatmaps, experiments and feature-flag matrix with usage/plan limits.
- Pendo help-centre overview: journeys, paths, funnels, feature adoption, guides, surveys, replay and integrations.

These are source-coverage observations, not final vendor support classifications. Dedicated feature, integration and pricing pages are still required. The pilot's source notes preserve URLs and extracted text/observations, not raw HTML. See `docs/vendor-source-pilot/PILOT_RESULTS.md`.

## Current repository layout

    geo-to-product-journey-analytics/
    ├── README.md
    ├── product/
    │   ├── pages/
    │   ├── components/
    │   └── data/
    ├── collector/
    │   ├── prompts/
    │   ├── src/
    │   └── tests/
    ├── data_pipeline/
    │   ├── src/
    │   └── tests/
    ├── analytics_engineering/
    │   ├── models/
    │   │   ├── staging/
    │   │   ├── intermediate/
    │   │   └── marts/
    │   └── tests/
    ├── collected_geo_data/
    │   ├── raw/
    │   └── processed/
    └── docs/

## Decisions to preserve

- Four platforms: PostHog, Amplitude, Mixpanel and Pendo.
- Comparison taxonomy: Core analytics (Core); User behaviour (Advanced); Experimentation (Advanced); Engagement (Advanced); Data and integration (Advanced/Optional).
- Capabilities: event analytics, funnels, retention analysis, user segmentation, user journeys, session replay, heatmaps, A/B testing, feature flags, in-app guidance and onboarding, surveys and feedback, APIs, data export, data warehouse integration, third-party data integration.
- Support statuses: Full, Partial, None, Unknown. Unknown != None.
- No numerical score, weighted score or universal winner.
- Feature selection drives the comparison table; show only selected features.
- Profiles are short overviews with identical section order.
- Product onboarding means helping end users learn/use the product, not vendor implementation onboarding.
- Monthly review is a policy for the implemented refresh process; do not claim reviews before they occur.
- Automate routine retrieval/validation; flag uncertain or material changes for exception review.
- Keep raw vendor page captures private and respect vendor terms; do not publish full copyrighted HTML.
- GEO collection starts with Gemini API and approximately 10–12 fixed prompts.
- Raw GEO observations are append-only JSONL; Python processing loads normalized observations into DuckDB.
- dbt Core + dbt-duckdb owns analytical SQL transformations, tests and documentation.
- Keep GEO observations separate from GA4 visitor analytics.
- Do not commit API keys, raw GEO datasets or generated DuckDB files.
- Initial MVP effort cap: 30 hours. No scope expansion without explicit agreement.

## Known issues and blockers

- Raw HTML capture has not yet been demonstrated. Need a local HTTP fetch proof of concept that saves response body and metadata.
- Need to map a targeted set of official source URLs to each capability and profile field.
- Need to test whether dynamic pages require browser-rendered DOM; use only when normal HTTP retrieval is insufficient.
- Vendor terms, robots/access rules, rate limits and copyright considerations must be checked before automated archival.
- Gemini API availability, quotas, model naming and current terms must be checked when GEO implementation begins.
- GA4 reporting may be delayed; validate event firing with debugging tools before relying on standard reports.

## Validation record

| Date | Area | Check | Result |
|---|---|---|---|
| 2026-12-03 | Vendor sources | Official page content discovery for four vendors | Useful capability/pricing content found; see pilot results |
| Not started | Raw page capture | HTTP response body + metadata archive | Pending |
| Not started | Website | Astro build | Pending |
| Not started | Collector | Unit tests / Ruff | Pending |
| Not started | GEO data | JSONL-to-DuckDB processing | Pending |
| Not started | Analytics | GA4 event verification | Pending |

## Time log

| Work item | Estimated hours | Actual hours | Notes |
|---|---:|---:|---|
| Planning, repository setup and data contracts | 1.5 | Not recorded | Track actual effort as work proceeds |
| Product requirements and vendor source discovery | Within planning/contingency; reassess | Not recorded | Do not infer actual hours from timestamps |

The overall 30-hour budget remains in `PROJECT_EXECUTION_PLAN.md`.

## Restart procedure

1. Read `PROJECT_GOALS.md`, `PROJECT_EXECUTION_PLAN.md`, `PROJECT_SPEC.md` and `PRODUCT_COMPARISON_PRD.md` in `docs/`.
2. Read this file for the last verified state, blockers and next action.
3. Review `docs/vendor-source-pilot/PILOT_RESULTS.md` and source page records.
4. Check latest repository commit and working tree before changing files.
5. Run checks relevant to the current task; do not assume previous checks still pass.
6. Update this file with outcome, commit reference, validation results, actual time and next action.

## Next action

Build a minimal local proof of concept for fetching a small sample of official vendor URLs over HTTP and saving:
- original response HTML;
- final URL and page title;
- collection timestamp;
- HTTP status and content type;
- collection method and content hash.

Test a few representative pages, including one likely dynamic/pricing page. Check terms and access restrictions first. Verify HTML is genuinely captured and readable before designing the full source registry or monthly workflow. Then expand the source map to the remaining comparison capabilities and profile requirements.

Do not begin full scheduled extraction until the limited capture test demonstrates the necessary content can be collected reliably.
