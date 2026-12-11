# ProductBench

**An evidence-led comparison of product analytics platforms, with an experiment in AI-generated product visibility.**

[Open ProductBench](https://gagadanalyst.github.io/geo-to-product-journey-analytics/) · [GEO benchmark](https://gagadanalyst.github.io/geo-to-product-journey-analytics/geo-benchmark/) · [Website analytics](https://gagadanalyst.github.io/geo-to-product-journey-analytics/website-analytics/) · [Methodology](https://gagadanalyst.github.io/geo-to-product-journey-analytics/methodology/)

ProductBench compares **PostHog, Amplitude, Mixpanel and Pendo** across **15 capabilities and 60 evidence-backed assessments**. The wider project measures how those platforms appear in a fixed set of AI prompts and separately instruments visitor behaviour on the comparison website.

## What the project demonstrates

- **Product and market research:** a consistent capability framework, traceable vendor evidence and transparent Full / Partial / None / Unknown classifications.
- **GEO measurement:** 11 fixed prompts, three model providers and matched baseline versus search-assisted conditions.
- **Analytics engineering:** Python collection and processing, append-only JSONL observations, DuckDB analysis and reproducible dashboard exports.
- **Product analytics:** GA4 event instrumentation and a separate website-analytics reporting workflow.

## Selected result

In one-repetition samples of 33 successful responses per condition, PostHog appeared in **78.8%** of baseline responses and **93.9%** of search-assisted responses. Pendo appeared in **81.8%** and **93.9%**, respectively. Amplitude and Mixpanel appeared in all responses in both conditions.

These are descriptive prompt-sample observations, not statistical or causal evidence that search improves real-world visibility. Capability-line extraction is heuristic and is not a factual-accuracy score.

## How it fits together

```mermaid
%%{init: {"theme":"base","themeVariables":{"primaryColor":"#EAF8FD","primaryTextColor":"#28343E","primaryBorderColor":"#21B6E8","lineColor":"#21B6E8","secondaryColor":"#E9EEF3","tertiaryColor":"#FFFFFF","fontFamily":"Arial, sans-serif"}}}%%
flowchart TB
    subgraph Product["ProductBench website"]
        Site["Astro comparison experience"]
        GA["GA4 events"]
        Site --> GA
    end

    subgraph GEO["GEO experiment"]
        Prompts["Versioned prompt library"]
        Search["Tavily context (search-assisted only)"]
        Models["Groq · Cloudflare · Cohere"]
        Prompts --> Models
        Search --> Models
        Models --> Raw["Raw JSONL responses"]
        Raw --> Python["Python processing"]
        Python --> DB["DuckDB"]
        DB --> Snapshot["Published GEO snapshot"]
    end

    GA --> GAReport["GA4 Exploration CSV"]
    GAReport --> GAImport["Validated Python importer"]
    GAImport --> GAView["Website analytics snapshot"]

    Snapshot --> Dashboard["Astro analytics pages"]
    GAView --> Dashboard
```

GEO prompt observations and GA4 visitor behaviour remain separate evidence streams. The project does not infer that AI mentions caused website visits or conversions.

## AI use and research integrity

AI tools supported parts of this portfolio project's planning, implementation, documentation and analysis. ChatGPT was used for collaborative planning and review, and Codex CLI assisted with scoped development tasks. The project author reviewed proposed changes, ran the available checks and remains responsible for the final implementation and conclusions.

AI models were also the subjects of the GEO experiment, not sources of verified product facts. The benchmark collected responses from Groq (GPT-OSS 120B), Cloudflare Workers AI (Llama 3.3 70B) and Cohere (Command R7B), with Tavily search context in the search-assisted condition. These generated responses are experimental observations; they are not endorsements, verified vendor documentation or ground truth. Product capability assessments are maintained separately using linked vendor evidence. Automated candidate-claim extraction is heuristic, and its limitations are documented in the [GEO findings](docs/GEO_FINDINGS.md).

## Technology

Astro · JavaScript · GitHub Pages · GA4 · Python · JSONL · DuckDB · Tavily · Groq · Cloudflare Workers AI · Cohere

## Explore the work

| Resource | What it contains |
|---|---|
| [GEO findings](docs/GEO_FINDINGS.md) | Sample, visibility results, status concordance and limitations |
| [Architecture](docs/ARCHITECTURE.md) | Components, data flow and separation of measurement streams |
| [Runbook](docs/RUNBOOK.md) | Setup, collection, processing, tests and dashboard refresh |
| [Methodology](https://gagadanalyst.github.io/geo-to-product-journey-analytics/methodology/) | Product assessment and experiment methodology |
| [Project specification](docs/PROJECT_SPEC.md) | Scope, data contracts and design decisions |

## Measurement caveat

The ProductBench GA4 snapshot currently reports zero users and sessions for **7 November–4 December 2026**. The instrumentation and import workflow are implemented, but this period does not yet support meaningful engagement conclusions.

---

Built as an individual portfolio project. [Source code](https://github.com/gagadanalyst/geo-to-product-journey-analytics).
