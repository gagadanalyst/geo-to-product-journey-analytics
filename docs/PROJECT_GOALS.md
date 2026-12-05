# Project goals

## Purpose

**GEO-to-Product Journey Analytics** is an individual portfolio project demonstrating practical skills in product research, Generative Engine Optimization (GEO), marketing measurement, product analytics and analytics engineering.

Its user-facing product is **ProductBench**, a static comparison experience for PostHog, Amplitude, Mixpanel and Pendo.

## What it measures

1. **Product capability evidence:** 60 assessments across 15 capabilities and four platforms, classified Full, Partial, None or Unknown with supporting research.
2. **AI-generated visibility:** a fixed 11-prompt library run against three provider/model combinations under baseline and search-assisted conditions.
3. **Website acquisition and engagement:** GA4 events and reporting for visitors interacting with ProductBench.

These are separate evidence streams. A brand mention in a model response is not a search impression, referral click or conversion. The project only describes AI-referred website traffic when GA4 source evidence supports that interpretation.

## Delivered approach

- Astro and JavaScript website hosted on GitHub Pages.
- GA4 instrumentation using a dedicated ProductBench property.
- Python GEO collector using Groq, Cloudflare Workers AI and Cohere.
- Tavily Search context for the search-assisted experiment.
- Raw GEO observations preserved as JSONL.
- Python processing and DuckDB analytical storage.
- Static GEO and website-analytics snapshots generated for the website.
- Written findings, methodology and reproducibility instructions.

## Measurement principles

- Keep the prompt set, provider/model IDs, condition and run metadata with each observation.
- Preserve raw responses; make processing repeatable.
- Define counting units, sample sizes and limitations alongside results.
- Distinguish response-level brand presence from literal occurrence counts.
- Treat candidate capability claims as heuristic extractions, not semantic fact checks.
- Treat status concordance as comparison with ProductBench assessments, not factual accuracy.
- Do not infer causality between GEO observations and website behaviour.

## Scope boundaries

The current MVP has no custom backend, authentication, user accounts, server-side database or BigQuery integration. GA4 reporting is refreshed through CSV exports. GEO processing uses Python and DuckDB; dbt is not part of the current execution path.

A measurable improvement in AI visibility is not a success requirement. Success is a usable public product, reproducible collection and processing, useful descriptive analysis, and transparent documentation.
