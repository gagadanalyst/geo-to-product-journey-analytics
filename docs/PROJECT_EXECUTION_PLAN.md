# Project execution plan

## Delivery objective

Deliver a compact, reproducible portfolio MVP within the original 30-hour planning budget. The project prioritises credible evidence and a working measurement workflow over infrastructure breadth.

The technology plan evolved during implementation. This document records the delivered approach rather than treating the original Gemini/BigQuery/dbt choices as outstanding requirements.

## Delivered technology

| Area | Implemented choice |
|---|---|
| Website | Astro + JavaScript |
| Hosting | GitHub Pages |
| Product analytics | GA4, dedicated ProductBench property |
| GEO providers | Groq, Cloudflare Workers AI and Cohere |
| Search context | Tavily Search for the search-assisted condition |
| Collection and processing | Python |
| Raw observations | JSONL |
| Analytical storage | DuckDB |
| Reporting | Static JSON snapshots rendered by Astro |
| Source control and automation | GitHub and GitHub Actions |

BigQuery was deferred. The current processing path uses Python and DuckDB SQL; dbt is not part of the current execution path. GA4 exports are refreshed manually from a saved Exploration.

## Execution phases and current outcome

| Phase | Outcome |
|---|---|
| Planning | Requirements, data contracts, product scope and methodology established |
| Website | ProductBench comparison experience delivered for four platforms and 15 capabilities |
| Deployment | Static site published on GitHub Pages |
| Instrumentation | Dedicated GA4 property and interaction events implemented; current exported period has no recorded activity |
| GEO collection | Versioned 11-prompt library and three-provider runner implemented with baseline and search-assisted modes |
| Data processing | Raw JSONL, Python processing, DuckDB tables/views and dashboard export implemented |
| Testing and documentation | Automated test workflows and build/link checks exist; runbook and portfolio documentation are being finalized |

## GEO experiment design

- Prompt library: `productbench_geo_prompt_library` v1.0.0, prompts P001–P011.
- Shared system prompt: v1.0.0.
- Providers: Groq (`openai/gpt-oss-120b`), Cloudflare Workers AI (`@cf/meta/llama-3.3-70b-instruct-fp8-fast`) and Cohere (`command-r7b-12-2024`).
- Conditions: baseline without external search; search-assisted with up to five Tavily results per prompt and repetition.
- Retrieved prompt-level result sets are shared across the three providers.
- Published comparison: one repetition, 33 successful responses per condition.

## Measurement boundaries

- GEO response visibility is not real-world search visibility or traffic.
- Search-assisted results are a single-repetition descriptive comparison, not a causal estimate.
- Capability extraction is keyword co-occurrence at response-line level.
- Status concordance is not a factual-accuracy score.
- GA4 visitor analytics remain separate from GEO response data.
- The current GA4 export covers 7 November–4 December 2026 and reports zero users and sessions; it does not support engagement conclusions.

## Original 30-hour budget

| Workstream | Planned hours |
|---|---:|
| Planning and repository setup | 1.5 |
| Website | 6.0 |
| Deployment | 1.5 |
| Instrumentation | 5.5 |
| GEO collection | 6.5 |
| Data processing | 3.5 |
| Testing and documentation | 2.5 |
| Contingency | 3.0 |
| **Total** | **30.0** |

Actual hours were not consistently recorded, so this budget is a planning estimate and must not be presented as verified time spent.

## Closure checklist

- [x] Public comparison website and core comparison experience.
- [x] GA4 instrumentation and manual CSV import workflow.
- [x] Versioned GEO prompt library and multi-provider collection runner.
- [x] Raw JSONL retention and DuckDB analytical processing.
- [x] Descriptive GEO findings and published reporting pages.
- [ ] Final documentation review, runbook verification and consolidated QA sign-off.

## Working principles

Keep changes scoped, review diffs manually, run relevant tests, and avoid adding infrastructure without a demonstrated analytical need. Never commit API keys, raw response datasets, generated DuckDB files or GA4 source CSVs.
