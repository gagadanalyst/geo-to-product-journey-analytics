# Project Goals

## Project

**ProductBench** — the product within GEO-to-Product Journey Analytics

*Measuring generative engine visibility, AI-driven acquisition and downstream product engagement.*

## Problem and opportunity

Generative AI systems are becoming another way people discover and evaluate software. However, a brand appearing in an AI-generated answer is not the same as receiving an impression, a referral visit or a product conversion. Those outcomes require different evidence and measurement methods.

ProductBench is the product-comparison website within this portfolio project; the wider project also includes a repeatable GEO measurement process. It examines what selected AI search prompts return, while separately measuring how visitors acquire, compare and shortlist product analytics platforms on the website.

## Purpose

Demonstrate practical skills across:

- Generative Engine Optimization (GEO) research and measurement.
- Marketing acquisition measurement and source analysis.
- Product analytics event design, funnels and engagement analysis.
- Python-based data collection and processing.
- SQL analysis using DuckDB.
- Clear communication of evidence, limitations and recommendations.

The website compares four product analytics platforms: PostHog, Amplitude, Mixpanel and Pendo. It is a portfolio experiment and comparison tool, not a claim of real-world adoption or implementation of those platforms.

## Objectives

1. Publish ProductBench, a useful, responsive comparison website with capability selection, platform comparison, recommendations and a visit-level shortlist.
2. Instrument meaningful website interactions in Google Analytics 4 (GA4).
3. Run a fixed library of public evaluation prompts against the Gemini API and preserve the responses as raw observations.
4. Structure prompt results into queryable DuckDB tables, retaining links to the original JSONL records.
5. Analyze platform mentions and citations across prompts, and analyze website acquisition and engagement independently.
6. Identify any demonstrable AI-referred website traffic without assuming that prompt mentions caused visits or conversions.
7. Produce concise findings, recommendations and a transparent account of methodology and limitations.

## Success criteria

The project is successful when it delivers:

- A working public website with the agreed comparison interactions.
- Verified GA4 events for the defined user journey.
- A repeatable GEO collection process with prompt, model, timestamp, response and collection metadata.
- Preserved raw JSONL responses and structured, queryable DuckDB records.
- Reproducible SQL analysis of mentions, citations, prompt categories and competitors.
- Basic acquisition and product-engagement analysis from GA4.
- Documented findings, limitations, run instructions and known data gaps.

A measurable increase in AI visibility is **not** a required success outcome. A small prompt sample may show no stable change, and that is a valid finding. The primary outcome is a credible measurement process and evidence-based analysis—not a guaranteed GEO uplift.

## Measurement principles

- Treat GEO prompt observations and GA4 visitor analytics as separate datasets.
- A brand mention is not an AI answer impression; a citation is not proof of a click.
- Do not infer causation between prompt visibility and website behaviour.
- Attribute AI referral traffic only when available referral/source evidence supports it.
- Record the prompt, provider/model and collection time so results can be interpreted in context.
- Preserve raw responses and document extraction failures or ambiguous mentions.
- Report sample size, collection coverage and methodological limitations alongside findings.

## Scope boundaries

The initial MVP is limited to four product analytics platforms, one GEO provider (Gemini), a fixed set of approximately 10–12 prompts, GA4 website analytics, Python processing, JSONL and DuckDB. BigQuery, a separate dashboard, a custom backend, authentication, user accounts and multi-provider GEO collection are deferred.
