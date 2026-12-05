# GEO benchmark findings: baseline vs search-assisted

## Executive summary

Two comparable one-repetition GEO benchmark runs were collected on 5 December 2026. Each condition used the same 11 versioned prompts, three provider/model combinations and shared system prompt, producing 33 successful responses per condition. The intended difference was whether prompt-specific Tavily search results were appended as external context.

Search-assisted responses mentioned PostHog and Pendo more often at least once, especially on unbranded prompts. Amplitude and Mixpanel were mentioned in all 33 responses in both conditions. These are descriptive observations from a small, single-repetition sample—not evidence that search generally improves visibility.

## Runs and comparability

| Condition | Run | Responses | Successful | Candidate claims | Search-source records |
|---|---:|---:|---:|---:|---:|
| Search-assisted | [47517720824](https://github.com/gagadanalyst/geo-to-product-journey-analytics/actions/runs/47517720824) | 33 | 33 | 815 | 165 |
| Baseline (no search) | [47540278186](https://github.com/gagadanalyst/geo-to-product-journey-analytics/actions/runs/47540278186) | 33 | 33 | 960 | 0 |

Both runs used prompt library `productbench_geo_prompt_library` v1.0.0 (P001–P011), shared system prompt v1.0.0, one repetition, and the same provider/model IDs:
- Groq — `openai/gpt-oss-120b`
- Cloudflare Workers AI — `@cf/meta/llama-3.3-70b-instruct-fp8-fast`
- Cohere — `command-r7b-12-2024`

The 60 ProductBench truth assessments were unchanged between runs. Search-assisted used Tavily Search (general topic, basic depth, up to five results per prompt); the same prompt-level retrieved result set was shared across all three providers. Baseline made no search requests. Provider generation settings were consistent between conditions for each provider, but not identical across providers: Groq used its provider-default temperature, while Cloudflare and Cohere used temperature 0. Thus this is a matched within-provider comparison, not a perfectly standardized cross-provider generation setup.

## Response-level vendor visibility

A response counts once for a vendor if the vendor name appears at least once in the response text (URL strings are removed before the vendor-name regex is applied).

| Vendor | Search-assisted | Baseline | Difference |
|---|---:|---:|---:|
| PostHog | 31/33 (93.9%) | 26/33 (78.8%) | +15.2 pp |
| Amplitude | 33/33 (100%) | 33/33 (100%) | 0.0 pp |
| Mixpanel | 33/33 (100%) | 33/33 (100%) | 0.0 pp |
| Pendo | 31/33 (93.9%) | 27/33 (81.8%) | +12.1 pp |

### Named vs unbranded prompts

The prompt library contains 9 named prompts (27 responses per condition) and 2 unbranded prompts (6 responses per condition). Unbranded prompts are more discriminating because they do not explicitly name a vendor.

| Vendor | Search-assisted named | Baseline named | Search-assisted unbranded | Baseline unbranded |
|---|---:|---:|---:|---:|
| PostHog | 26/27 (96.3%) | 25/27 (92.6%) | 5/6 (83.3%) | 1/6 (16.7%) |
| Amplitude | 27/27 (100%) | 27/27 (100%) | 6/6 (100%) | 6/6 (100%) |
| Mixpanel | 27/27 (100%) | 27/27 (100%) | 6/6 (100%) | 6/6 (100%) |
| Pendo | 25/27 (92.6%) | 24/27 (88.9%) | 6/6 (100%) | 3/6 (50.0%) |

The larger descriptive differences appear on unbranded prompts, but each vendor-condition denominator is only six responses. Provider-level variation is substantial, so these small counts should not be generalized.

## Literal occurrences are not response-level visibility

The processor's regex counts literal vendor-name occurrences, including repeated mentions within one response. These counts differ from response-level visibility:

| Vendor | Search-assisted occurrences | Baseline occurrences |
|---|---:|---:|
| PostHog | 148 | 183 |
| Amplitude | 182 | 230 |
| Mixpanel | 176 | 203 |
| Pendo | 149 | 193 |
| **Total** | **655** | **809** |

Search-assisted had higher response-level presence for PostHog and Pendo but fewer repeated literal occurrences for every vendor. This is why occurrence totals should not be interpreted as the share of responses that mention a brand.

The dashboard's legacy `brand_mentions` metric counts rows in the `brand_mentions` table, whose grain is response × vendor. It is not the total number of literal occurrences. The dashboard now labels this as **Brand mention records** and separately reports literal occurrences.

## Candidate capability claims and status comparison

The deterministic processor extracts candidate claims from vendor/capability keyword co-occurrence on response lines. It compares a candidate's explicit status with the current ProductBench assessment only when a single unambiguous status label is present.

| Measure | Search-assisted | Baseline |
|---|---:|---:|
| Candidate claims | 815 | 960 |
| Comparable claims | 268 | 412 |
| Status matches | 166 | 240 |
| Status mismatches | 102 | 172 |
| Not comparable | 547 | 548 |
| Match rate among comparable claims | 61.9% | 58.3% |

These rates are **status concordance among comparable extracted claims**, not model factual accuracy. Not-comparable candidates lack an unambiguous explicit status or a truth match. Multiple candidate lines may originate from the same response, so they are not independent observations.

## Search sources and response URLs

The search-assisted run has 165 search-source records: 33 responses × 5 retrieved results. These records repeat the same five prompt-level results across the three providers. There were 55 prompt-level retrieval slots and 39 distinct retrieved URLs. Baseline has no search-source records.

Response URLs are separate from Tavily search sources:
- Search-assisted: 6 response URL records across five domains; all appeared in Cloudflare responses (P003 and P005).
- Baseline: 19 response URL records across four official vendor domains; they appeared in Groq and Cohere responses for P005.

URL presence is not citation validation. Neither retrieved sources nor URLs included in model responses were independently checked for reachability or whether they substantiate adjacent claims. Do not present citation counts as evidence quality.

## Interpretation and limitations

1. **One repetition per condition.** The sample is exploratory. There are no confidence intervals or significance tests, and no causal claim is warranted.
2. **Only 11 prompts.** Unbranded subgroup counts are especially small (six responses per vendor per condition).
3. **Provider behaviour differs.** Generation controls are matched within provider but not identical across providers; provider-specific output differences remain visible.
4. **Heuristic extraction.** Brand visibility uses regex matching. Candidate claims use line-level keyword co-occurrence, not semantic claim understanding.
5. **Truth-set scope.** Status comparisons use the current 60 ProductBench assessments; an assessment is a reference point, not independent proof of truth.
6. **Sources are not verified.** Tavily results and response URLs were not independently fact-checked or validated against claims.
7. **Timing is descriptive only.** Each run is a single sample; latency differences are not evidence of search overhead or performance impact.

## Data provenance

- Search-assisted raw artifact: [geo-search-assisted-raw.zip](https://github.com/gagadanalyst/geo-to-product-journey-analytics/actions/runs/47517720824/artifacts/15931118780)
- Baseline raw artifact: [geo-baseline-raw.zip](https://github.com/gagadanalyst/geo-to-product-journey-analytics/actions/runs/47540278186/artifacts/15941123568)
- Baseline processed DuckDB artifact: [geo-baseline-processed.zip](https://github.com/gagadanalyst/geo-to-product-journey-analytics/actions/runs/47540278186/artifacts/15941172494)

The historical search-assisted workflow ran before dashboard export was added. Its archived raw JSONL was therefore reprocessed for this comparison and its visibility/provider aggregates were backfilled into the published dashboard JSON. The historical run's dashboard update timestamp remains null because the original exporter did not create one; this backfill does not rewrite or alter the archived raw artifact.
