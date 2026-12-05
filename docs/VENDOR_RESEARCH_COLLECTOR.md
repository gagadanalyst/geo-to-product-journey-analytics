# Vendor research evidence collector

The collector extends the existing `collector/src/vendor_page_probe.py` pilot. It fetches only HTTPS URLs explicitly listed in a researcher-maintained CSV manifest, checks each site's `robots.txt`, applies the probe's timeout and response-size limit, and preserves the response body with a SHA-256 hash and retrieval metadata.

## Run

```bash
python collector/src/vendor_research_collector.py \
  --manifest collector/research_sources.csv \
  --output-dir collected_vendor_research/run-001
```

The starter manifest contains the four existing pilot URLs. Add the remaining approved product and documentation URLs as research scope expands; use official vendor sources rather than guessed URLs. Each row has required `vendor` and `url`, plus optional `capability_id`, pipe-separated literal `search_terms`, and `source_type`.

If no search terms are supplied, all visible text passages from the page are emitted for review. Search terms are literal candidate filters, not semantic matching.

## Outputs

Each run writes a new directory containing original response bodies in `captures/`, `source_records.json`, `evidence_candidates.jsonl`, a reviewer-friendly `evidence_review.csv`, and `run_summary.json`.

The collector does not assign Full / Partial / None / Unknown. Candidate records remain pending; reviewers must verify the passage, product scope, plan/add-on dependencies and capability definition. A lack of a matching passage is not evidence of None. The approved truth dataset is never modified by this command.

## Limits

This is a lightweight public-page collector, not a crawler. It does not bypass access controls, execute JavaScript, crawl links or authenticate. Some vendor documentation may require client-side rendering or disallow automated retrieval; those sources are recorded as skipped/failed and need an appropriate manual review. Each run uses a new output directory and does not overwrite earlier captures.
