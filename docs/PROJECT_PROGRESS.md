# Project Progress and Restart Notes

> This file is the operational handover record. Update it after each meaningful task so work can resume after an interruption or in a new conversation.

## Current status

- **Project:** GEO-to-Product Journey Analytics
- **Current phase:** Phase 1 — planning, repository setup and data contracts
- **Status:** Project goals, execution plan, specification and component-level repository scaffold are in place.
- **Implementation status:** Product, collector, processing and dbt implementation have not started.
- **Time tracking:** Record actual hours from the start of implementation/setup. Do not infer time spent from commit dates.

## Completed

- [x] Agreed the MVP purpose, scope and success criteria.
- [x] Locked the initial toolchain: Astro + JavaScript, GitHub Pages, Codex CLI with manual review, GA4, Gemini API, Python, JSONL and DuckDB.
- [x] Deferred BigQuery and a separate dashboard.
- [x] Agreed dbt Core + dbt-duckdb for analytical transformations.
- [x] Agreed the component structure: product, collector, data_pipeline, analytics_engineering, collected_geo_data and docs.
- [x] Created project goals, execution plan and development specification.
- [x] Agreed the repository layout, including collected_geo_data/raw/ and collected_geo_data/processed/.
- [x] Move project documentation into docs/ and update repository links.
- [x] Add the progress/restart record and baseline .gitignore.
- [ ] Define the static product platform/capability data contract.
- [ ] Define the raw GEO JSONL observation contract and processed DuckDB entities.
- [ ] Configure the dbt project after the data contracts are agreed.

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

Astro configuration and package management will be added when product implementation begins. Configure Astro to use product/ as its source directory. Add dbt project configuration after the analytical data contract is agreed. Keep collected datasets and DuckDB files out of Git.

## Decisions to preserve

- Four comparison platforms: PostHog, Amplitude, Mixpanel and Pendo.
- GEO collection starts with Gemini API and approximately 10–12 fixed prompts.
- Raw GEO observations are append-only JSONL; Python processing loads normalized observations into DuckDB.
- dbt Core + dbt-duckdb owns analytical SQL transformations, tests and model documentation.
- Keep GEO observations separate from GA4 visitor analytics.
- Never equate an AI mention/citation with an impression/click or claim causation for website behaviour.
- Do not commit API keys, raw collected data or generated DuckDB files.
- Initial MVP effort cap: 30 hours. No scope expansion without an explicit decision.

## Known issues and blockers

- No implementation blockers recorded.
- Gemini API availability, quotas, model naming and current terms must be checked when collection implementation begins.
- GA4 reporting may be delayed; validate event firing with debugging tools before relying on standard reports.

## Validation record

| Date | Area | Check | Result |
|---|---|---|---|
| Not started | Website | Astro build | Pending |
| Not started | Collector | Unit tests / Ruff | Pending |
| Not started | GEO data | JSONL-to-DuckDB processing | Pending |
| Not started | Analytics | GA4 event verification | Pending |

## Time log

| Work item | Estimated hours | Actual hours | Notes |
|---|---:|---:|---|
| Planning, repository setup and data contracts | 1.5 | Not recorded | Track actual effort as work proceeds |

The phase estimates and overall 30-hour budget are maintained in PROJECT_EXECUTION_PLAN.md.

## Restart procedure

1. Read PROJECT_GOALS.md, PROJECT_EXECUTION_PLAN.md and PROJECT_SPEC.md in docs/.
2. Read this file for the last verified state, open task, blockers and next action.
3. Check the latest repository commit and working tree before changing files.
4. Run the documented checks relevant to the current task; do not assume previous checks still pass.
5. Update this file with the task outcome, commit reference, validation results, actual time and next action.

### Next action

Finish the repository organization and baseline ignore rules, then define the two small data contracts:
- Static platform/capability records used by the Astro site.
- GEO prompt-runner JSONL observation records and the corresponding processed DuckDB entities.

Then configure dbt-duckdb against the agreed analytical schema. Do not start full product or collector implementation until the contracts are agreed.
