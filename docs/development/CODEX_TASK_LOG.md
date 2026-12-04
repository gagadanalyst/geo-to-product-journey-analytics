# Codex Task Log

This file is the chronological record of completed Codex CLI tasks for the project. Add future entries at the end using the template below. Keep original user instructions distinct from outcomes, and label any reconstruction clearly.

## History sources and limits

- The accessible local Codex history contains one session file: `~/.codex/sessions/2026/12/03/rollout-2026-12-03T12-14-23-01a23ce6-6d3f-7393-8bdf-7d4d2d35c7f9.jsonl` (session ID `01a23ce6-6d3f-7393-8bdf-7d4d2d35c7f9`). It contains the project prompts beginning with the HTTP capture probe. Event line numbers below refer to that JSONL file.
- The accessible session index contains one entry. The local history listing has 16 entries, but it does not provide the missing earlier task prompts. No earlier Codex session files for this project were found.
- Git history, commit messages, merged PR references, and project documentation are available and used to verify outcomes and chronology. They cannot establish the exact wording of missing prompts.
- Local shell history and unrelated conversations were not copied into this log. No secrets or unrelated conversation content are included.
- Dates are 2026-12-03 where supported by Git or the session date. Detailed start/end times are omitted unless material; commit and prompt chronology establish ordering.

## Task 1 — Initial repository and product structure

**Date:** 2026-12-03<br>
**Prompt source:** Earlier original prompt not available in the accessible Codex session history.
**Original prompt/instructions:** **Reconstructed summary — not the original prompt.** Establish the project documentation and repository scaffold, then agree and record a component-oriented structure for the product website, collector, data pipeline, analytics engineering/dbt layer, and collected data. Keep the project plans and technology choices aligned with the agreed MVP.

**Scope and constraints:** Repository organization and planning documentation; no application behavior was implemented. The recorded plan set a 30-hour MVP cap and selected Astro/JavaScript, Python, JSONL, DuckDB, dbt Core/dbt-duckdb, GA4, and Gemini API. The structure was revised to remove obsolete root `src/` and `sql/` scaffolds.

**Outcome:** Project goals, specification, execution plan, progress notes, README links, and component directories were established. The structure separates `product/`, `collector/`, `data_pipeline/`, `analytics_engineering/`, and `collected_geo_data/`.

**Validation:** Git history and current project documentation were reviewed. No test result for this documentation/scaffolding work is recorded.

**Related history:** Commits `b754532` through `33f8c2e`; PR #1 (`chore/reorganize-project-docs-and-scaffold`). Component structure commits include `2a655f2`, `c7a8284`, `e0e096e`, `2112697`, `4ca8796`, `41a1226`, `347d096`, `0dfb503`, and `dc02ce0`; PR #2 (`chore/add-project-component-structure`).

## Task 2 — Product comparison requirements and website structure

**Date:** 2026-12-03<br>
**Prompt source:** Earlier original prompt not available in the accessible Codex session history.
**Original prompt/instructions:** **Reconstructed summary — not the original prompt.** Define the requirements baseline for an independent product analytics comparison experience and align it with the agreed website component structure. Specify the four vendors, capability taxonomy, evidence-led comparison, profile pages, and visitor interactions.

**Scope and constraints:** Requirements/documentation only. The baseline prohibits a universal winner, numeric or weighted score, and treating Unknown as None. It distinguishes project-defined categories from vendor terminology and requires evidence, plan limitations, dependencies, and uncertainty to remain visible.

**Outcome:** `docs/PRODUCT_COMPARISON_PRD.md` records the purpose, target users, four vendors (PostHog, Amplitude, Mixpanel, Pendo), five categories and 15 capabilities, support-status definitions, comparison interactions, and common vendor-profile structure. Product pages, interactions, and application behavior were not implemented in this task.

**Validation:** The PRD and project structure documentation are present. No automated test result is recorded for this documentation task.

**Related history:** `63331a6` (`docs: add product comparison PRD`); the component structure is recorded in `60d3b67` and associated PR #2. The PRD and source pilot were included in PR #3 (`docs/vendor-source-pilot-prd`, merge `d134fbf`).

## Task 3 — Official vendor source discovery pilot

**Date:** 2026-12-03<br>
**Prompt source:** Original prompt not found in the accessible Codex session history.
**Original prompt/instructions:** **Reconstructed summary — not the original prompt.** Investigate a small set of official product, pricing, and help-centre pages for the four in-scope vendors; record source URLs, observed content coverage, access limitations, and research gaps to test whether public vendor pages can inform the comparison.

**Scope and constraints:** Pilot research and documentation, not final capability classifications or comprehensive vendor research. The pilot covered PostHog product analytics, Amplitude product analytics, Mixpanel pricing, and a Pendo help-centre tour. Source observations were explicitly limited to the pages reviewed.

**Outcome:** `docs/vendor-source-pilot/` contains the pilot index, results, and one page note per vendor. The records summarize source feasibility and gaps; they are not complete feature assessments.

**Validation:** The pilot recorded useful capability and pricing material across all four sources, while noting that raw HTML capture and scheduling had not yet been tested. No automated test result is recorded.

**Related history:** `37d3f35`, `5a196e9`, `b22ef20`, `6f16f37`, `ff55b5d`, `b2913b0`, and `84fa3a2`; merged in PR #3 (`d134fbf`).

## Task 4 — `vendor_page_probe.py` HTTP collection prototype

**Date:** 2026-12-03<br>
**Original prompt:** Recovered verbatim from Codex session `01a23ce6-6d3f-7393-8bdf-7d4d2d35c7f9`, event line 12.

> ## Task: Build a minimal vendor page HTTP capture probe
>
> Create a small Python proof of concept to test ordinary HTTP retrieval of four official vendor pages:
>
> 1. https://posthog.com/docs/product-analytics
> 2. https://www.amplitude.com/docs/analytics/product-analytics
> 3. https://mixpanel.com/pricing/
> 4. https://support.pendo.io/hc/en-us/articles/20826000368411-Take-a-tour-of-Pendo
>
> ### Requirements
>
> - Use Python standard library only. No new dependencies.
> - Put the script at `collector/src/vendor_page_probe.py`.
> - Check each domain's `robots.txt` before attempting page retrieval. Skip a page if the applicable rules disallow retrieval.
> - Use a descriptive User-Agent.
> - Use a reasonable request timeout and a 5 MB maximum response size.
> - Do not bypass access restrictions, authentication, rate limits or blocking.
> - Use ordinary HTTP only; do not use Playwright or browser automation.
> - Save original response bodies locally, outside the Git repository, under `~/.local/share/geo-product-source-pilot/`.
> - Save one JSON metadata record per attempted page containing:
>   - requested URL
>   - final URL
>   - page title, if extractable
>   - collection timestamp (UTC)
>   - HTTP status
>   - content type
>   - response byte count
>   - SHA-256 content hash
>   - collection method
>   - outcome or error
> - Preserve HTML responses exactly as received. Do not rewrite or normalize the saved response.
> - Print a concise summary showing success, skip or failure for each page.
> - Do not overwrite previous runs. Use a timestamped run directory.
>
> ### Validation
>
> Add a few focused tests for:
> - HTML title extraction
> - content hashing
> - maximum response size handling
> - robots disallow handling
>
> Do not change the existing product, data pipeline or dbt structure. Do not create a monthly workflow.
>
> Before finishing, show me the diff and explain how to run the probe. Do not commit anything.

**Scope and constraints:** Ordinary HTTP retrieval only; robots rules, response-size and timeout limits, descriptive User-Agent, raw response preservation, local timestamped output, metadata, and focused tests. No browser automation, bypassing restrictions, workflow scheduling, or Git commit.

**Outcome:** The probe and its tests were created. The later extraction task states that the local capture pilot succeeded for all four pages; captures and metadata were stored outside the repository.

**Validation:** Focused probe tests cover title extraction, SHA-256, maximum-size rejection, and robots disallow. The final relevant suite later passed all 30 tests (see Task 8). Per-run HTTP status details are retained in local capture metadata, not reproduced here.

**Related history:** Prompt event line 12. The probe and tests were included in `b9c00b5` (`feat: add vendor source research and evidence validation`); no separate commit or PR is recorded.

## Task 5 — `extract_vendor_page_text.py` HTML-to-text prototype

**Date:** 2026-12-03<br>
**Original prompt:** Recovered verbatim from session event line 59.

> ## Task: Build a minimal vendor HTML-to-text extraction proof of concept
>
> ### Context
> The local HTTP capture pilot succeeded for all four official vendor pages. The saved HTML and metadata are outside the repository:
>
> `~/.local/share/geo-product-source-pilot/run-20261203T172350.371099Z/`
>
> The directory contains four `.body` HTML files and four corresponding `.json` metadata files.
>
> Build a small extraction experiment using these existing files. Do not retrieve the pages again.
>
> ### Objective
> Convert captured HTML into readable, structured text blocks, retaining source provenance so that the extracted content can later support evidence-based product capability assessments.
>
> ### Implementation
> 1. Create `collector/src/extract_vendor_page_text.py`.
> 2. Use Python standard library only. Do not add dependencies.
> 3. Read the four HTML bodies and their matching metadata JSON files.
> 4. Parse HTML using `html.parser.HTMLParser`.
> 5. Exclude content inside `script`, `style`, `noscript`, and `svg` elements.
> 6. Exclude obvious navigation and layout noise where practical, such as `nav`, `footer`, and `aside`. Do not aggressively remove content based on assumptions about its meaning.
> 7. Preserve useful structural boundaries and block types, particularly:
>    - headings
>    - paragraphs
>    - list items
>    - table cells or rows, where practical
> 8. Normalize whitespace within each extracted block.
> 9. Preserve the original order of blocks.
> 10. Do not silently discard repeated content unless it is an exact, clearly redundant extraction artifact. Prefer preserving content over aggressive deduplication.
>
> ### Output
> Write one JSONL file outside the repository, under:
>
> `~/.local/share/geo-product-source-pilot/`
>
> Use a new timestamped extraction-run directory. Do not overwrite previous results.
>
> Each JSONL record should represent one source page and include:
> - vendor/source identifier derived from the filename
> - requested URL
> - final URL
> - page title
> - original collection timestamp
> - original HTML SHA-256 from capture metadata
> - extraction timestamp in UTC
> - extracted text blocks, each with its block type and text
> - total block count
> - total extracted character count
>
> Use the original capture metadata rather than inventing or re-deriving its provenance.
>
> ### Tests
> Add focused tests covering:
> - script/style/noscript/SVG exclusion
> - heading, paragraph and list-item extraction
> - whitespace normalization
> - preservation of block order
> - handling of empty or missing text
> - matching the HTML file to its metadata
>
> Use the repository's existing test conventions. Do not add dependencies.
>
> ### Constraints
> - No HTTP requests or network access.
> - No browser automation or Playwright.
> - No Gemini or other LLM calls.
> - No semantic classification or capability support statuses.
> - No database, DuckDB or dbt integration.
> - No scheduled workflow.
> - No changes to the existing HTTP capture probe.
> - Do not store extracted vendor content in Git.
> - Keep implementation and tests small and straightforward.
>
> ### Acceptance criteria
> - All four existing captures can be processed.
> - Output is valid JSONL with four source records.
> - Text is substantially more readable than the previous diagnostic output.
> - Headings and content structure are retained.
> - Provenance is traceable to the original capture metadata.
> - Tests pass.
>
> Show me the complete diff, the test command and the extraction command. Do not commit.

**Later prompt refinements:** The following related prompts are recovered verbatim from the same session.

### Read-only extraction audit (event line 132)

> Inspect the vendor HTML extraction POC and its four JSONL outputs.
>
> This is a read-only validation task. Do not modify files, add dependencies, commit, or start capability classification.
>
> Review:
> - `collector/src/extract_vendor_page_text.py`
> - Its focused tests
> - The JSONL output from `~/.local/share/geo-product-source-pilot/extraction-run-20261203T173119.931128Z/`
> - The corresponding original HTML captures and metadata.
>
> Report:
>
> 1. Actual JSONL schema and whether each record has a stable vendor/source ID.
> 2. Whether original requested/final URLs, collection timestamp and HTML SHA-256 are preserved.
> 3. Why Mixpanel contains three identical H1 blocks and whether the duplication is in the original HTML.
> 4. Whether Pendo navigation content can be distinguished from article content.
> 5. Whether Mixpanel pricing tables exist in the HTML and whether the current extraction preserves their row/column relationships.
> 6. Whether PostHog substantive page content is being omitted by the extractor.
> 7. Current test results and any gaps against the original extraction requirements.
>
> For each issue, distinguish confirmed problems from possible improvements. Recommend the smallest necessary changes, but do not implement them.

### Context and source-group extraction improvements (event line 236)

> Improve the existing vendor HTML extraction POC based on the validation findings.
>
> Keep the implementation simple and use Python standard library only.
>
> Scope:
>
> 1. Preserve lightweight source context for extracted blocks:
>    - semantic scope, such as main/article/body;
>    - optional ancestor path;
>    - optional group identifier when a meaningful source container exists.
>
> 2. Exclude clearly unrelated Pendo navigation and help-centre chrome while retaining article content.
>
> 3. Capture meaningful standalone link/button labels, without indiscriminately extracting every UI label.
>
> 4. Handle Mixpanel's three known responsive H1 variants so the same heading is not emitted three times. Do not introduce global text deduplication.
>
> 5. Preserve pricing-card grouping where identifiable in the source HTML. Do not fabricate semantic table rows or columns.
>
> 6. Make URL-derived vendor source IDs collision-resistant using a deterministic URL hash suffix.
>
> 7. Add focused tests for:
>    - semantic article/main scope;
>    - navigation represented by div elements;
>    - responsive duplicate headings;
>    - standalone link/button labels;
>    - group preservation;
>    - missing or mismatched metadata;
>    - deterministic source IDs.
>
> Constraints:
> - Do not make HTTP requests.
> - Read existing captures and metadata.
> - Keep outputs in a new timestamped directory under `~/.local/share/geo-product-source-pilot/`.
> - Do not overwrite the original extraction run.
> - Do not add dependencies.
> - Do not introduce browser automation, LLM classification, database loading, dbt, or scheduling.
> - Do not commit.
>
> After implementation:
> - Run the full existing test suite.
> - Extract all four existing captures again.
> - Report record counts, block counts, character counts and test results.
> - Show representative Mixpanel pricing-card blocks and Pendo article blocks.
> - Confirm provenance fields remain unchanged and match the original capture metadata.

### Read-only extraction quality audit (event line 382)

> Perform a read-only quality audit of the latest vendor extraction output:
>
> `~/.local/share/geo-product-source-pilot/extraction-run-20261203T174842.039156Z/vendor_page_text.jsonl`
>
> Focus especially on Mixpanel, which now has 2,154 blocks and 60,899 characters compared with 269 blocks and 24,976 characters in the previous run.
>
> Report:
>
> 1. Block counts by type and semantic scope for each vendor.
> 2. The 20 most frequent exact duplicate text values per vendor, with counts and block context.
> 3. Whether Mixpanel contains repeated navigation, footer, or responsive content.
> 4. All distinct Mixpanel group/card IDs, with representative headings and text for each.
> 5. Whether pricing-plan content is clearly associated with the correct card.
> 6. Whether Pendo and Amplitude contain useful article content without unrelated page chrome.
> 7. Whether PostHog's additional link/button text is useful.
> 8. Any evidence of missing substantive content.
>
> Compare with the original HTML and previous extraction where useful.
>
> Do not modify files, make HTTP requests, add tests, or commit. Finish with a concise assessment: accept as-is, or identify the smallest correction needed.

### Final targeted extraction corrections (event line 483)

> Make the final targeted corrections to the vendor HTML extraction POC.
>
> Use the latest audit findings and existing extractor implementation.
>
> Required changes:
>
> 1. Nested link/button text:
>    - When a paragraph or other text element is nested inside an already captured link or button, do not emit a second block for the same label.
>    - Preserve the link/button block and its useful context.
>    - Do not suppress unrelated text elsewhere in the container.
>
> 2. Mixpanel comparison grouping:
>    - Assign the existing plan group IDs (`card1`, `card2`, `card3`) to comparison blocks when their ancestor path unambiguously identifies the corresponding Free, Growth or Enterprise plan container.
>    - Reuse the existing group identifiers.
>    - Do not infer a group from incidental text or ambiguous ancestor paths.
>    - Keep summary-card and comparison content associated with the same plan.
>
> 3. PostHog controls:
>    - Exclude page controls such as `Copy page`, `Helpful` and `Could be better`.
>    - Retain meaningful product documentation links and useful product actions.
>    - Do not solve this by excluding all buttons.
>
> 4. Responsive content:
>    - Preserve desktop/mobile availability variants and their context.
>    - Do not introduce global deduplication or collapse these variants.
>
> Tests:
> - Nested paragraph inside link/button is emitted only once.
> - Independent paragraphs remain intact.
> - Mixpanel comparison blocks receive the correct plan group.
> - Ambiguous plan paths do not receive a group.
> - PostHog product links remain while page feedback controls are excluded.
> - Responsive availability variants remain distinct and identifiable.
> - Existing extraction and probe tests continue to pass.
>
> Constraints:
> - Python standard library only.
> - No HTTP requests.
> - Use the four existing saved HTML captures and metadata.
> - Write results to a new timestamped extraction directory outside the repository.
> - Do not overwrite previous runs.
> - Do not add browser automation, LLM classification, database loading, dbt or scheduling.
> - Do not commit.
>
> After implementation:
> - Run the full test suite.
> - Re-extract all four pages.
> - Report block and character counts.
> - Show representative Mixpanel comparison blocks for all three plans.
> - Show PostHog retained links and excluded controls.
> - Confirm responsive availability variants remain distinguishable.
> - Confirm provenance fields still match the original capture metadata.

**Scope and constraints:** Read only the four saved HTML captures and matching metadata; use stdlib `HTMLParser`; preserve ordered structured blocks and provenance; write JSONL outside Git in timestamped directories. Subsequent instructions refined useful context and filtering but prohibited global deduplication, semantic classification, network retrieval, and broader product/pipeline work.

**Outcome:** The extractor was iteratively refined and the final four-page output was written outside the repository under `extraction-run-20261203T175819.688128Z/`. It retains provenance, context/group information, meaningful links, responsive variants, and selected exclusions. The captures and extracted vendor content remain local.

**Validation:** Focused extractor tests were added and passed. The final extraction reported four records and these block/character counts: Mixpanel 2,136 / 60,678; PostHog 32 / 1,771; Pendo 130 / 14,490; Amplitude 60 / 4,974. Desktop/mobile availability variants remained distinguishable, provenance matched original capture metadata, and representative Mixpanel/Pendo blocks were reviewed. The complete relevant suite later passed 30 tests.

**Related history:** Prompt events 59, 132, 236, 382, and 483. Extractor/tests were included in `b9c00b5`; no separate commit or PR is recorded.

## Task 6 — Vendor research snapshots

**Date:** 2026-12-03<br>
**Original prompt:** Recovered verbatim from session event line 554.

> Create curated Markdown research snapshots for the four vendor product analytics sources.
>
> Repository:
> `geo-to-product-journey-analytics`
>
> Use:
> - The validated extracted JSONL:
>   `~/.local/share/geo-product-source-pilot/extraction-run-20261203T175819.688128Z/vendor_page_text.jsonl`
> - The corresponding original HTML captures and metadata.
> - Existing vendor pilot documentation under `docs/vendor-source-pilot/`.
>
> Create:
>
> `docs/research/vendor_sources/README.md`
> `docs/research/vendor_sources/posthog.md`
> `docs/research/vendor_sources/amplitude.md`
> `docs/research/vendor_sources/mixpanel.md`
> `docs/research/vendor_sources/pendo.md`
>
> For each vendor, document:
>
> 1. Source title, official URL, access date (2026-12-03), and page update date if explicitly available.
> 2. A concise description of what the source establishes.
> 3. Relevant capability claims, organized using the project's five agreed categories:
>    - Core analytics
>    - User behaviour
>    - Experimentation
>    - Engagement
>    - Data and integration
> 4. Short supporting excerpts or faithful summaries, with traceability to source ID and extracted block index/context.
> 5. Explicit product, plan, add-on or subscription restrictions found in the source.
> 6. Related official documentation links found in the captured content or existing pilot notes.
> 7. Important gaps: capabilities not established by this source.
> 8. Ambiguities requiring further research.
>
> The README should explain:
> - These are dated research snapshots, not live vendor documentation.
> - The snapshots cover only the captured pages, not each vendor's entire product.
> - Original HTML and extracted JSONL remain local and are not committed.
> - Evidence must not be interpreted as proof of complete feature support.
> - The snapshots will inform a later evidence schema and capability assessment.
>
> Constraints:
> - Do not make HTTP requests.
> - Do not copy entire pages or dump all extracted blocks into Markdown.
> - Do not invent claims, URLs, product boundaries or plan restrictions.
> - Distinguish explicit evidence from inference.
> - Do not assign final Full/Partial/None/Unknown support statuses.
> - Do not modify the existing PRD, feature catalogue or website.
> - Do not add dependencies or code.
> - Do not commit.
>
> After writing, report:
> - Files created.
> - Evidence coverage by vendor and category.
> - Important unresolved questions.
> - Any claims for which the extracted source provides insufficient evidence.
> - Confirmation that all claims can be traced to the local source captures.

**Scope and constraints:** Curated documentation from the validated local JSONL, captures, metadata, and pilot notes only. No HTTP, code, dependencies, full-page reproduction, final support statuses, or changes to the PRD/catalogue/site.

**Outcome:** Created `docs/research/vendor_sources/README.md` and snapshots for the four vendors. The snapshots identify dated source evidence and limitations; they are not live documentation or comprehensive product assessments.

**Validation:** The assistant report records 187 cited block indexes checked against the local JSONL, and source IDs, collection timestamps, and HTML hashes checked against original metadata. No automated test was requested or recorded.

**Related history:** Prompt event line 554; included in `b9c00b5`. No separate commit or PR is recorded.

## Task 7 — `EVIDENCE_RECORD_SCHEMA.md` and eight examples

**Date:** 2026-12-03<br>
**Original prompt:** Recovered verbatim from session event line 689.

> Design a minimal evidence-record schema for the GEO-to-Product Journey Analytics project.
>
> Use the four curated research snapshots in:
> `docs/research/vendor_sources/`
>
> Also consult:
> - `docs/PRODUCT_COMPARISON_PRD.md`
> - `docs/vendor-source-pilot/`
> - The agreed 15-capability catalogue.
>
> Task:
>
> 1. Propose a JSON evidence-record schema.
> 2. Define required and optional fields, types, allowed values and field meanings.
> 3. Keep source evidence separate from interpretation and final capability assessment.
> 4. Support multiple source-block references for one evidence record.
> 5. Preserve source ID, URL, capture date, original HTML SHA-256 and block-level context where available.
> 6. Represent product/module boundaries, add-ons, plan restrictions and dependencies without assuming they are known.
> 7. Allow evidence types such as support, limitation, dependency and context.
> 8. Explain how multiple evidence records can contribute to one capability assessment.
> 9. Include 6–8 realistic example records using evidence from the existing snapshots, covering all four vendors.
> 10. Include at least one example of a limitation, one of an unknown plan boundary, and one where evidence is insufficient to establish a capability.
>
> Validation:
> - Every example must trace to an actual cited source block in the snapshots and local JSONL.
> - Do not invent evidence or plan restrictions.
> - Do not assign Full, Partial, None or Unknown support classifications.
> - Do not introduce numeric scores or weights.
>
> Constraints:
> - This is a schema design task, not pipeline implementation.
> - Do not add Python code, database tables, dbt models, APIs or automation.
> - Do not modify the existing PRD, feature catalogue, snapshots or website.
> - Do not make HTTP requests.
> - Do not commit.
>
> Create:
> `docs/research/EVIDENCE_RECORD_SCHEMA.md`
>
> Finish with a concise report covering schema decisions, examples, unresolved design questions and validation results.

**Recovered follow-up prompts:** Events 785, 894, and 929 are preserved verbatim below.

### Extraction provenance and schema review (event line 785)

> Review and refine `docs/research/EVIDENCE_RECORD_SCHEMA.md` based on the following review findings.
>
> This is a documentation/schema-design task. Do not implement the evidence pipeline.
>
> ## 1. Extraction artifact provenance
>
> Block indexes refer to the extracted JSONL, not directly to the original HTML.
>
> Add an `extraction` provenance object that identifies the exact extraction artifact, including:
> - extraction run ID;
> - extractor version, if available in the existing implementation;
> - output filename;
> - JSONL SHA-256, if it can be calculated from the existing local output.
>
> Use the validated extraction run:
>
> `~/.local/share/geo-product-source-pilot/extraction-run-20261203T175819.688128Z/vendor_page_text.jsonl`
>
> Do not invent an extractor version. If unavailable, explicitly document that limitation.
>
> Keep original HTML provenance separate from extraction artifact provenance.
>
> ## 2. Correct example reference consistency
>
> Review all eight example records.
>
> In particular, inspect the Amplitude view-access example, where evidence references are `[8, 19, 20]` but product-scope references are `[5, 19, 20]`.
>
> Check the actual cited blocks. If block 5 supports the product boundary, explain its role and ensure the schema represents it consistently. Otherwise correct the references.
>
> Apply the same consistency check to all nested `source_reference_indexes` fields.
>
> ## 3. Tighten JSON Schema validation
>
> Review nested object definitions and make the smallest useful improvements.
>
> Consider:
> - requiring `relationship` when `product_scope` is present;
> - requiring source references when a product boundary is asserted;
> - requiring non-empty arrays when reference arrays are supplied;
> - clarifying when access-condition and dependency objects should exist.
>
> Do not make fields mandatory if the source genuinely may not establish that information. Preserve the distinction between `not_stated`, `unavailable` and `not_applicable`.
>
> ## 4. Capability IDs
>
> Document the 15 proposed machine-readable capability IDs as the project's canonical IDs for schema version 1, subject to the existing PRD catalogue remaining unchanged.
>
> Keep display labels separate from machine-readable identifiers.
>
> Do not modify the PRD or feature catalogue.
>
> ## 5. Capture versioning and review
>
> Document a simple policy:
> - a changed original HTML SHA-256 represents a new source capture version;
> - old capture and evidence records are not silently overwritten;
> - no elaborate version-management service is needed.
>
> Do not add numeric confidence scores or approval workflows.
>
> Defer formal source-quality review and assessment approval until actual capability assessments are introduced.
>
> ## Constraints
>
> - Modify only `docs/research/EVIDENCE_RECORD_SCHEMA.md`.
> - Do not change the eight examples except where needed to correct inconsistencies.
> - Do not add code, dependencies, database tables, dbt models, tests or automation.
> - Do not make HTTP requests.
> - Do not commit.
>
> ## Final report
>
> Explain:
> 1. What changed.
> 2. The extraction provenance values used and how the JSONL hash was calculated.
> 3. How the Amplitude reference discrepancy was resolved.
> 4. Which schema validations were tightened.
> 5. The versioning and capability-ID decisions.
> 6. Any unresolved limitations.
>
> Do not claim validation that was not performed.

### Exact targeted schema edits (event line 894)

> Make only the following corrections to `docs/research/EVIDENCE_RECORD_SCHEMA.md`:
>
> 1. Remove the stale design question asking whether to use readable capability IDs or immutable catalogue IDs. The document already defines the 15 capability IDs as canonical for schema version 1.
> 2. In the Mixpanel Free-plan example, change `product_scope.module_name` from `"Free plan"` to `null`. Keep `relationship` as `"not_stated"`.
> 3. In the PostHog event analytics example, change `product_scope` to:
>    - `product_name`: `"PostHog"`
>    - `module_name`: `"Product Analytics"`
>    - `relationship`: `"module"`
>    - Keep `source_reference_indexes`: `[1, 18]`.
> 4. Extend the cross-field validation note to state that the future Python validator must also verify that each `capability_id` belongs to its declared `category_id`.
>
> Do not modify any other content or files. Do not implement the validator, stage files, or commit.
>
> After editing, run:
>
> ```bash
> git diff --no-index --check /dev/null docs/research/EVIDENCE_RECORD_SCHEMA.md
> ```
>
> Report the exact changes and command result.

### Read-only validator design review (event line 929)

> Review the frozen `docs/research/EVIDENCE_RECORD_SCHEMA.md` and propose the smallest maintainable structure for implementing validation of its eight example records.
>
> The schema and examples are currently embedded in Markdown. Recommend whether to:
> - extract the JSON Schema and examples into separate machine-readable files, or
> - validate the existing Markdown code blocks directly.
>
> Requirements:
> 1. Keep one authoritative copy of the schema and examples.
> 2. Preserve the human-readable documentation.
> 3. Avoid unnecessary dependencies and abstractions.
> 4. Support explicit date, date-time and URI format validation.
> 5. Support the two cross-field checks described in the document:
>    - referenced block indexes must exist in `evidence.references`;
>    - each capability ID must belong to its declared category ID.
>
> Do not modify any files or implement the validator yet. Return your recommended file layout, trade-offs, and a minimal implementation plan.

**Scope and constraints:** Documentation/schema design only. Keep evidence separate from interpretation and future support assessment; examples must be traceable to cited source blocks and must not invent restrictions or assign support statuses. The refinements preserved the eight examples except for specifically requested consistency corrections.

**Outcome:** `docs/research/EVIDENCE_RECORD_SCHEMA.md` contains the proposed Draft 2020-12 schema, field explanations, provenance model, capability/category IDs, versioning policy, and eight examples. Capture provenance and extraction-artifact provenance are represented separately. No pipeline was implemented in this task.

**Validation:** Example block references were reviewed against the local extracted JSONL during the schema work. The schema and examples were subsequently exercised by the validator (Task 8), which passed all eight records. Exact intermediate review outputs are not recorded here.

**Related history:** Prompt events 689, 785, 894, and 929. Schema file was included in `b9c00b5`; no separate commit or PR is recorded.

## Task 8 — Evidence-record validator, tests, and corrections

**Date:** 2026-12-03<br>
**Original implementation prompt:** Recovered verbatim from session event line 995.

> Implement the evidence-record validator based on the approved recommendation.
>
> First inspect the existing repository structure, `requirements-dev.txt` (if present), and `docs/research/EVIDENCE_RECORD_SCHEMA.md`.
>
> Scope:
>
> 1. Keep `docs/research/EVIDENCE_RECORD_SCHEMA.md` as the single authoritative copy of the schema and eight example records.
> 2. Create `scripts/validate_evidence_record_schema.py`.
> 3. Extract exactly one JSON Schema block from the "Proposed JSON Schema" section and exactly one JSON array containing eight example records from the "Example records" section. Fail clearly if the expected sections, code blocks, or record count are incorrect.
> 4. Validate all eight records using JSON Schema Draft 2020-12 and an enabled `FormatChecker`.
> 5. Ensure date, timezone-bearing date-time, and absolute HTTP(S) URI values are validated. Add narrowly scoped custom format checks if the standard checker does not enforce these requirements.
> 6. Add capability/category pairing constraints to the JSON Schema itself. Do not maintain a duplicate capability mapping in Python.
> 7. Implement the cross-field check: every source reference index in `product_scope`, `access_conditions`, and `dependencies` must exist in that record's `evidence.references[].block_index`.
> 8. Report useful errors identifying the example record and failing field.
> 9. Add `jsonschema` to the existing development dependency file if one exists; otherwise create `requirements-dev.txt`. Avoid unnecessary dependencies.
> 10. Run the validator and the existing relevant tests.
>
> Constraints:
> - Do not implement support-status assessment, vendor research automation, confidence scoring, approval workflows, or other features.
> - Do not redesign the schema.
> - Do not modify the eight examples unless a genuine validation inconsistency requires correction. Explain any necessary correction.
> - Keep the implementation small and readable.
> - Do not commit or push.
>
> At the end, report changed files, validation results, tests run, and any remaining limitations.

**Recovered follow-up prompts:** Events 1133, 1212, and 1245 are preserved verbatim below.

### Targeted validator improvements (event line 1133)

> Review and make only the following targeted improvements to the evidence-record validator.
>
> Files:
> - `scripts/validate_evidence_record_schema.py`
> - `collector/tests/test_validate_evidence_record_schema.py`
>
> 1. Update timezone-bearing date-time validation to accept valid ISO 8601 date-times with a timezone, including timestamps without seconds, while rejecting timestamps without a timezone and invalid calendar/time values.
> 2. Tighten absolute HTTP(S) URI validation. Require a valid hostname and reject malformed ports, while continuing to reject relative URLs and non-HTTP(S) schemes.
> 3. In cross-field reference validation, explicitly exclude booleans from integer block indexes. Do not silently treat malformed index values as valid when the helper is called independently.
> 4. Add focused tests for:
>    - Valid timezone-bearing date-times with and without seconds.
>    - Missing timezone and invalid date/time.
>    - Valid HTTP(S) URLs, relative URLs, invalid hostnames and malformed ports.
>    - Boolean block indexes.
>    - Missing, duplicate or malformed Markdown sections/code blocks.
>    - An incorrect example-record count.
> 5. Replace the broad `except Exception` in `main()` with appropriate specific exception handling. Unexpected programming errors should not be silently presented as ordinary validation setup failures.
>
> Constraints:
> - Do not change the eight example records.
> - Do not redesign the JSON Schema or add new features.
> - Keep the changes limited to these two files.
> - Run the validator and all relevant tests.
> - Do not commit or push.
>
> Report the exact changes and test results.

### Read-only validator audit (event line 1212)

> Perform a final read-only review of the evidence-record validator implementation.
>
> Inspect:
> - `scripts/validate_evidence_record_schema.py`
> - `collector/tests/test_validate_evidence_record_schema.py`
> - `docs/research/EVIDENCE_RECORD_SCHEMA.md`
> - `requirements-dev.txt`
>
> Verify:
> 1. All eight examples remain unchanged.
> 2. The schema contains all 15 capability/category pairings.
> 3. Markdown extraction fails clearly on missing, duplicate or malformed required blocks.
> 4. Date-time and HTTP(S) URI format checks enforce the documented requirements.
> 5. Cross-field reference checks reject invalid, boolean and negative indexes.
> 6. Tests cover the important success and failure cases.
> 7. No unrelated files were changed during the validator work.
>
> Do not modify files. Report any remaining issues and whether the implementation is ready to commit.

### Empty-port URI correction (event line 1245)

> Fix the HTTP(S) URI validation edge case in `scripts/validate_evidence_record_schema.py`.
>
> Requirements:
> 1. Explicitly reject an authority ending in an empty port delimiter (`:`), including `https://example.com:` and `https://example.com:/path`.
> 2. Preserve acceptance of valid HTTP and HTTPS URLs with and without explicit valid ports.
> 3. Add focused tests for empty ports, including the two examples above.
> 4. Run the focused validator tests and the full validator.
> 5. Modify only the validator and its focused test file.
> 6. Do not commit or push.
>
> Report the changes and test results.

**Scope and constraints:** The Markdown remains the sole schema/example source. The validator uses `jsonschema`; no evidence ingestion or support classification was added. The only later validator changes were targeted format, cross-field, Markdown-error, and test improvements.

**Outcome:** Added `scripts/validate_evidence_record_schema.py`, `collector/tests/test_validate_evidence_record_schema.py`, and `requirements-dev.txt`. Added pairing constraints to the embedded schema and corrected nullable formatted fields to express “formatted string or null.” The validator now checks timezone-bearing ISO-format dates, absolute HTTP(S) URIs with host/port validation, and source-reference membership. A final fix explicitly rejects an empty port delimiter.

**Validation:** The validator reported “Validated 8 evidence example records against Draft 2020-12.” The focused validator tests passed (9 tests) after the empty-port fix. The full `collector/tests` suite passed 30 tests during the preceding validator review. `git diff --check` and Python compilation also passed during implementation/review. These results were observed on 2026-12-03.

**Related history:** Prompt events 995, 1133, 1212, and 1245. Validator, tests, schema, research snapshots, and dependency declaration were grouped in `b9c00b5` (`feat: add vendor source research and evidence validation`); no separate validator PR is recorded.

## Task 9 — Vendor starting pages and parallel assessment workflow

**Date:** 2026-12-03<br>
**Prompt source:** Session `01a23ce6-6d3f-7393-8bdf-7d4d2d35c7f9`, user event line 1527; original text preserved below.
**Previous attempt:** The user identified the earlier request for this documentation update as incomplete. No completed implementation outcome was recorded for that attempt. This entry records the completion and does not create a duplicate historical task.

### Original instructions (verbatim)

> # Task: Complete the pending vendor research documentation update
>
> The previous task to update vendor research documentation and establish a parallel four-vendor assessment workflow was not completed.
>
> Complete that task now.
>
> ## 1. Update vendor starting pages
>
> Update `docs/research/vendor_sources/README.md` and the relevant vendor snapshots with the following official starting pages.
>
> ### PostHog
> - https://posthog.com/products
> - https://posthog.com/docs/product-analytics
> - https://posthog.com/pricing
> - https://posthog.com/docs/experiments
>
> ### Amplitude
> - https://amplitude.com/docs
> - https://amplitude.com/docs/analytics
> - https://www.amplitude.com/solutions/product
> - https://www.amplitude.com/pricing
> - https://amplitude.com/docs/heatmaps
>
> ### Mixpanel
> - https://mixpanel.com/pricing/
> - https://docs.mixpanel.com/
> - https://mixpanel.com/data-pipelines/
>
> ### Pendo
> - https://www.pendo.io/pricing/
> - https://www.pendo.io/
> - https://support.pendo.io/
> - https://support.pendo.io/hc/en-us/articles/20826000368411-Take-a-tour-of-Pendo
>
> Verify URLs and record redirects or access problems. Do not claim that pages have been collected or assessed merely because they are listed.
>
> Preserve the December 3 pilot findings and historical evidence.
>
> ## 2. Document the shared research strategy
>
> For all four vendors:
>
> 1. Begin with consolidated product and pricing pages.
> 2. Map information to all 15 capabilities.
> 3. Identify direct evidence, indirect evidence and gaps.
> 4. Visit additional official documentation only to resolve gaps, plan restrictions, dependencies and product boundaries.
> 5. Preserve source provenance and access dates.
> 6. Produce complete assessments for all 15 capabilities.
>
> These pages are starting points, not sufficient evidence by default.
>
> ## 3. Establish parallel assessment workflow
>
> Document the agreed combined scope:
>
> - PostHog: 15 capabilities.
> - Amplitude: 15 capabilities.
> - Mixpanel: 15 capabilities.
> - Pendo: 15 capabilities.
> - Total: 60 vendor-capability assessments.
>
> Research and assessment should proceed across all four vendors in parallel. Keep evidence logically separated by vendor. Perform one consolidated validation after all four assessments are produced.
>
> Preserve the agreed statuses, tier rules, product boundaries, concise explanations, evidence references and unresolved questions.
>
> Do not create actual capability assessments in this task.
>
> ## 4. Scope
>
> Update:
> - `docs/research/vendor_sources/README.md`
> - Relevant vendor snapshot files.
> - A shared workflow document if useful.
>
> Do not change the evidence schema, validator, source code, tests, collector or historical research findings.
>
> ## 5. Mandatory task log update
>
> Append this task chronologically to `docs/development/CODEX_TASK_LOG.md`.
>
> Include the exact instructions from this task, date, scope, changed files, outcome and validation results.
>
> Also record the previous attempt as incomplete or superseded if useful, without inventing an outcome or duplicating historical tasks.
>
> Preserve all existing entries. This task-log update is mandatory.
>
> For every future Codex task, continue appending the exact task instructions and verified outcome to this file.
>
> ## 6. Validation and final report
>
> Check:
> - All four vendors have the correct starting pages.
> - URLs and redirects are accurately documented.
> - The shared strategy is consistent.
> - All 15 capabilities and the 60-assessment scope are represented correctly.
> - Historical evidence and the evidence schema remain unchanged.
> - The task log contains this task.
>
> Run relevant documentation checks and `git diff --check`.
>
> Do not commit or push. Show the complete diff and report the changed files and validation results.

**Scope and constraints:** Update only the vendor source index, relevant vendor snapshots, a shared workflow document, and this task log. Preserve historical findings and the schema/validator. Do not create assessments or modify application behavior, tests, collectors, or raw captures. No commit or PR was requested.

**Files changed:** `docs/research/vendor_sources/README.md`; `posthog.md`, `amplitude.md`, `mixpanel.md`, and `pendo.md`; `RESEARCH_AND_ASSESSMENT_WORKFLOW.md` (created); and this log.

**Outcome:** Verified and listed official starting pages, recording observed redirects and the unresolved Mixpanel product-page URL separately. Defined the common targeted research process, 60-assessment parallel scope, uniform evidence/status rules, and one consolidated validation pass. No actual capability assessments were created; historical findings were preserved.

**Validation:** Checked all 16 supplied URLs. Fifteen opened; the Mixpanel `https://mixpanel.com/data-pipelines/` URL could not be opened by the URL verification tool, and no redirect/final URL could be established. Recorded the redirects for Mixpanel's docs root and Pendo's support root, and verified the separate official Mixpanel Data Pipelines documentation page. Documentation checks confirmed all requested URLs appear in the README and corresponding snapshots; all 15 capabilities, four vendor workstreams, 60 assessments, evidence distinctions, and one consolidated validation pass appear in the workflow. The exact task prompt is preserved here. `git diff --check` passed; the existing evidence validator passed all eight examples. The schema, validator, and validator tests are unchanged. No application/test execution was needed for this documentation-only change.

**Related history:** No commit or PR; not requested.

## Task 10 — Complete all 60 evidence-backed vendor capability assessments

**Date:** 2026-12-03
**Prompt source:** Current Codex conversation; exact instructions copied from the active session record.
**Status:** Completed — all 60 rows are present and validated; Unknown rows retain open research questions.

### Original instructions (verbatim)

> # Task: Complete all 60 evidence-backed vendor capability assessments
>
> Complete the GEO-to-Product Journey Analytics vendor comparison research for all four vendors and all 15 agreed capabilities in one coordinated task.
>
> ## 1. Objective and scope
>
> Assess:
>
> - PostHog — 15 capabilities
> - Amplitude — 15 capabilities
> - Mixpanel — 15 capabilities
> - Pendo — 15 capabilities
>
> **Total: 60 vendor-capability assessments.**
>
> Read these project documents first:
>
> - `docs/PRODUCT_COMPARISON_PRD.md`
> - `docs/research/EVIDENCE_RECORD_SCHEMA.md`
> - `docs/research/vendor_sources/README.md`
> - `docs/research/vendor_sources/RESEARCH_AND_ASSESSMENT_WORKFLOW.md`
> - All four existing vendor research snapshots.
> - `docs/development/CODEX_TASK_LOG.md`
>
> Use the existing capability definitions and evidence rules. Do not expand the catalogue or change requirements.
>
> ## 2. Work efficiently
>
> Use four logically separate vendor workstreams in parallel. Complete the research and assessment coverage for all four vendors before performing one consolidated validation.
>
> Avoid unnecessary intermediate documents, prototypes, frameworks, validators or duplicated summaries. Prefer one structured assessment file per vendor, plus the evidence records needed to support them.
>
> Stay within the project's 30-hour total effort cap. Prioritize completing the evidence-backed comparison rather than polishing documentation.
>
> ## 3. Research and source collection
>
> Use existing December 3 research snapshots, captured HTML, extraction JSONL and evidence examples as historical inputs.
>
> For each vendor:
>
> 1. Start with the consolidated official product and pricing pages listed in the vendor source index.
> 2. Map the evidence to all 15 capabilities.
> 3. Follow only relevant official links to resolve specific capability, pricing, dependency and product-boundary questions.
> 4. Prioritize official product pages, technical documentation, integration documentation and pricing/plan pages.
> 5. Record access dates, URLs, redirects, source identifiers and provenance.
> 6. Distinguish direct evidence, indirect evidence and unresolved gaps.
>
> Use the existing `vendor_page_probe.py` and `extract_vendor_page_text.py` where appropriate. Follow their existing safeguards:
>
> - Check robots.txt.
> - Ordinary HTTP only.
> - Descriptive User-Agent, timeout and response-size limit.
> - No authentication bypass, access-control bypass, anti-bot circumvention or browser automation.
> - Preserve original HTML responses.
> - Keep raw HTML and extraction runs outside Git under the existing local data directory.
> - Use timestamped run directories; do not overwrite historical captures.
>
> Do not crawl entire documentation sites. Target only pages needed to answer identified questions. If a page cannot be accessed, record that limitation and continue with available evidence.
>
> Do not claim that a source was captured or verified unless the local artifacts or actual retrieval results establish that fact.
>
> ## 4. Evidence records
>
> Use the existing schema in `docs/research/EVIDENCE_RECORD_SCHEMA.md`.
>
> Create evidence observations for material claims that support or limit capability assessments. Preserve:
>
> - Vendor and source identity.
> - Source URL and final URL.
> - Access/capture dates.
> - Original HTML SHA-256 where captured.
> - Extraction run and JSONL hash where applicable.
> - Exact extraction block references.
> - Evidence type: support, limitation, dependency or context.
> - Capability mapping.
> - Product/module scope and plan/access conditions where established.
> - Analyst interpretation and unresolved questions.
>
> Keep evidence observations separate from final assessment conclusions.
>
> Do not modify the existing evidence schema or its eight historical examples merely to accommodate new records. If a schema limitation genuinely prevents a required record, document it and stop rather than silently changing the schema.
>
> ## 5. Assessment artifact
>
> Inspect the existing documentation and choose the simplest practical representation for the 60 final assessments. Prefer one structured file per vendor, with all 15 capabilities in the agreed order.
>
> Do not create a new assessment framework or application code.
>
> Each assessment must contain:
>
> - Vendor ID.
> - Capability ID and category.
> - Status: `Full`, `Partial`, `None` or `Unknown`.
> - Actual vendor plan/tier and availability, when established.
> - Product delivery boundary.
> - Concise explanation and material limitations.
> - References to supporting evidence records and source URLs.
> - Unresolved questions, where applicable.
> - Assessment date.
>
> Use stable IDs for evidence records so references remain traceable.
>
> ## 6. Apply the agreed status and product-boundary rules
>
> - **Full:** the defined capability is directly available within the stated product boundary.
> - **Partial:** only part of the defined capability is provided, or a material functional limitation applies.
> - **None:** evidence supports absence within a clearly stated product boundary. A page's silence is not evidence of absence.
> - **Unknown:** available evidence is insufficient, ambiguous or conflicting. Unknown is not None.
>
> A paid tier requirement alone does not reduce Full to Partial. Preserve actual vendor plan names.
>
> Distinguish explicitly:
>
> - Native functionality.
> - First-party modules belonging to the evaluated product.
> - Separate products.
> - Paid add-ons or subscriptions.
> - Third-party integrations.
>
> Do not silently count a separate product or third-party integration as native functionality. Explain the boundary used.
>
> Do not infer support from marketing language alone. A feature name or broad claim is not sufficient to establish the defined capability.
>
> Do not invent pricing, tiers, availability, technical behavior or evidence references.
>
> If evidence is insufficient, use Unknown and explain the gap. Do not force a conclusion simply to fill all 60 rows.
>
> No numeric scores, weighted rankings, automatic winner or generic platform ranking.
>
> ## 7. One consolidated validation
>
> After all four vendor workstreams are complete, validate the full 60-assessment set together.
>
> Check:
>
> 1. Exactly four vendors and 15 capabilities per vendor.
> 2. All five categories and capability mappings are correct.
> 3. Every assessment has an allowed status and a concise explanation.
> 4. Every evidence reference resolves to an existing evidence record.
> 5. Evidence records point to the correct vendor, source and extraction blocks.
> 6. Source provenance and hashes are consistent with the actual local artifacts.
> 7. Actual tier names and plan restrictions are supported by sources.
> 8. Paid-tier requirements have not incorrectly caused Partial classifications.
> 9. Native functionality, first-party modules, separate products/add-ons and third-party integrations are distinguished.
> 10. None classifications have affirmative supporting evidence.
> 11. Unknown classifications explain what remains unresolved.
> 12. No unsupported claims, invented evidence, scores or rankings remain.
> 13. December 3 historical pilot findings remain identifiable and unaltered.
>
> Correct issues discovered during this consolidated pass, then rerun the relevant validation.
>
> Do not build a complex validation framework. Use simple scripts or focused checks only if genuinely useful.
>
> ## 8. Documentation and task log
>
> Update the vendor research index and relevant documentation only as needed to point to the new evidence and assessment artifacts.
>
> Preserve historical snapshots. Do not rewrite them as if they were newly collected.
>
> **Mandatory:** Append this task to `docs/development/CODEX_TASK_LOG.md` chronologically.
>
> Include:
> - The exact instructions from this task.
> - Date and scope.
> - Changed and created files.
> - Four-vendor/60-assessment completion outcome.
> - Source collection and extraction outcomes.
> - Consolidated validation commands and results.
> - Remaining gaps or limitations.
> - Any incomplete work.
>
> Preserve previous entries. Do not duplicate the task if resuming it; update the existing entry with verified progress and final outcomes.
>
> For every future Codex task, continue recording the exact instructions and verified outcomes in this log.
>
> ## 9. Constraints and final report
>
> - Do not modify application behavior, website pages, GA4 instrumentation or deployment configuration.
> - Do not change the existing evidence-record schema, historical examples or validator unless explicitly necessary and approved.
> - Do not commit, push or open a PR.
> - Do not include raw vendor HTML or private captures in Git.
> - Avoid unrelated refactoring and unnecessary dependencies.
> - Keep the task resumable if context or usage limits interrupt it.
>
> At completion, report:
>
> 1. All created and modified files.
> 2. Assessment counts by vendor and status.
> 3. Evidence-record counts by vendor and evidence type.
> 4. Source collection/extraction outcomes.
> 5. Consolidated validation results.
> 6. Remaining Unknown assessments and unresolved questions.
> 7. Any work not completed.
>
> Show `git status --short`, `git diff --stat`, `git diff --check`, and the relevant diffs. Include untracked files in the review; do not assume ordinary `git diff` shows them.

**Scope and constraints:** Research and assess 15 capabilities for each of PostHog, Amplitude, Mixpanel, and Pendo. Use the existing schema and status rules; keep evidence observations separate from conclusions. Preserve the historical December 3 pilot and raw data. Do not change application behavior, the evidence schema, validator, tests, collector, or capture behavior except for running the existing tools as required. No commit, push, or PR.

**Outcome:** Created one assessment JSON file per vendor under `docs/research/assessments/` and one vendor-separated evidence JSONL under `docs/research/evidence_records/`. All four files contain 15 capability rows in PRD order: PostHog 5 Full / 10 Unknown; Amplitude 4 Full / 11 Unknown; Mixpanel 8 Full / 7 Unknown; Pendo 12 Full / 3 Unknown. Overall: 29 Full, 31 Unknown, 0 Partial and 0 None. There are 49 evidence records: PostHog 5 support / 3 context; Amplitude 3 support / 1 limitation; Mixpanel 4 support / 4 limitation / 2 dependency / 3 context; Pendo 14 support / 10 limitation. Updated the vendor source README with artifact links and transparent collection outcomes. Historical snapshots, schema, examples, validator, code and tests were not modified.

**Source collection and extraction:** The existing probe created `~/.local/share/geo-product-source-pilot/run-20261204T042330.935599Z/`. Across 48 targeted URLs, 36 requests were skipped because the probe could not retrieve `robots.txt` for PostHog, Amplitude or Mixpanel; 11 Pendo pages were captured successfully and one candidate Pendo data-export article returned HTTP 404. Existing December 3 capture/extraction artifacts for all four vendors were used as historical evidence. The successful Pendo pages were extracted without changing the extractor into `extraction-run-20261204T043244.502459Z/vendor_page_text.jsonl` (11 source records; SHA-256 `5754348730f213d01fee1c08cb7582774ab5e6ef79f52f95dee35113e6068f81`). Raw bodies and extracted JSONL remain outside Git.

**Validation:** `python scripts/validate_evidence_record_schema.py` passed for the eight authoritative embedded examples. `python -m unittest discover -s collector/tests -v` passed all 30 existing tests. The consolidated inline validation checked four assessment files and 60 unique capability/category rows, all 49 evidence records against the embedded Draft 2020-12 schema, evidence IDs/vendor/capability attribution, original HTML hashes and capture metadata, extraction JSONL hashes, source IDs, block indexes and block context, and nested source-reference consistency; result: zero errors. An attempted `python -m pytest collector/tests -q` could not run because pytest is not installed; unittest discovery is the repository's working test command. `git diff --check` is recorded in the final task review.

**Remaining gaps / incomplete research:** The 31 Unknown rows remain unresolved; no absence was inferred from silence. PostHog, Amplitude and Mixpanel supplementary pages were not locally captured because their robots files could not be retrieved, so their rows rely only on the December 3 pilot captures. Pendo's captured sources do not settle heatmaps, product-level A/B testing or feature-flag management; exact paid-plan Replay/Guides boundaries also need reconciliation. Mixpanel's captured pricing matrix does not establish reusable segmentation, full replay and feature-flag behavior, heatmap behavior, or named third-party connector coverage. Current browser research that lacked local capture/extraction provenance was not used as evidence records. The assessment set is complete as 60 rows but is not a fully resolved assessment: follow-up collection and research remain necessary before publishing conclusions.

**Related history:** Not recorded; no commit or PR was created.

**Related history:** Not recorded; this task is in progress.

## Task 11 — Capture and extract supplementary official vendor documentation

**Date:** 2026-12-04<br>
**Prompt source:** Current Codex conversation; exact instructions copied from the active session record.
**Status:** Completed for all listed URLs. Eleven pages were skipped when robots.txt could not be retrieved; all four Pendo pages were captured and extracted.

### Original instructions (verbatim)

> # Task 11 — Capture and extract supplementary official vendor documentation
>
> ## Objective
>
> Expand the existing local source collection for the GEO-to-Product Journey Analytics project so we can investigate unresolved vendor capability assessments.
>
> Prioritize Amplitude and PostHog, then Pendo. Reuse the existing HTTP probe and HTML-to-text extractor. Do not redesign either tool.
>
> ## Source URLs
>
> ### Amplitude
> 1. https://amplitude.com/docs/analytics
> 2. https://amplitude.com/docs/analytics/session-replay
> 3. https://amplitude.com/docs/heatmaps
> 4. https://amplitude.com/docs/guides-and-surveys
> 5. https://amplitude.com/docs/guides-and-surveys/guide-overview
> 6. https://amplitude.com/docs/session-replay/overview
>
> ### PostHog
> 1. https://posthog.com/docs/data/cohorts
> 2. https://posthog.com/docs/session-replay
> 3. https://posthog.com/docs/experiments
> 4. https://posthog.com/docs/surveys
> 5. https://posthog.com/docs/toolbar/heatmaps
>
> ### Pendo
> 1. https://support.pendo.io/hc/en-us/articles/360031950372-Feature-heatmap
> 2. https://support.pendo.io/hc/en-us/articles/37754430083611-A-B-testing-with-guides
> 3. https://support.pendo.io/hc/en-us/articles/40690798780827-Understand-the-Guides-product-and-plan-differences
> 4. https://support.pendo.io/hc/en-us/articles/27370731453083-View-and-manage-tagged-Features
>
> ## Requirements
>
> 1. Inspect the existing probe and extractor interfaces and their current CLI help before running them. Do not assume command-line arguments.
> 2. Use the existing `collector/src/vendor_page_probe.py` and `collector/src/extract_vendor_page_text.py`.
> 3. Save captures and extraction output in the existing local-only source-pilot storage location. Do not commit raw HTML or extracted JSONL.
> 4. Respect robots.txt, HTTP restrictions, timeouts and response-size limits. Do not bypass access controls, robots restrictions, bot protections or authentication.
> 5. Do not introduce browser automation or a new collection mechanism.
> 6. Preserve the original URL, final URL, capture timestamp, HTTP status, content type, byte count and SHA-256 metadata.
> 7. Record every URL outcome: captured, skipped, blocked, failed or redirected. Distinguish robots.txt retrieval failures from explicit disallow rules and ordinary HTTP failures.
> 8. Run extraction only on successfully captured HTML and use the existing extractor without redesign.
> 9. Report extraction counts and output location. Check that source provenance matches the capture metadata.
> 10. Do not create evidence records, change assessment statuses, edit assessment JSON, change the evidence schema, change its validator or add new tests in this task.
> 11. Do not retry blocked sources through alternative methods. Report them for a later decision.
> 12. Mixpanel is deliberately outside this capture batch; do not broaden the task.
>
> ## Acceptance criteria
>
> - Every listed URL has a recorded outcome.
> - All permitted successful captures are saved locally with metadata.
> - Extraction runs successfully against successful captures.
> - Capture and extraction provenance is checked.
> - Existing collector tests and evidence-schema validator are run if practical; report any unavailable dependencies.
> - No existing assessment, schema, validator or source-pilot code is changed.
> - No commit or push.
>
> ## Mandatory task log requirement
>
> Append this task's exact instructions and verified outcomes chronologically to `docs/development/CODEX_TASK_LOG.md`.
>
> Preserve all previous entries. Mark the task as completed only after verification. Record the exact prompt text, not a reconstructed summary. If this task is resumed, update its existing entry instead of creating a duplicate.
>
> ## Final report
>
> Report:
> - URLs attempted and outcomes by vendor.
> - Robots.txt results and any access restrictions.
> - Capture run directory and extraction run directory.
> - Capture and extraction counts by vendor.
> - Provenance validation results.
> - Tests and validation results.
> - Files changed in the repository.
> - Confirmation that no assessments or evidence records were modified.
> - Confirmation that no commit or push was made.

**Scope and constraints:** Captured only the 15 supplied Amplitude, PostHog and Pendo URLs with the existing robots-aware HTTP probe. Mixpanel was excluded. No browser automation, retries after robots retrieval failures, assessment/evidence changes, schema/validator edits, tests additions, or commits/pushes.

**Outcome and URL results:** All 15 URLs have metadata outcomes in `run-20261204T051518.977671Z`. All six Amplitude URLs and five PostHog URLs were skipped because the probe could not retrieve their respective robots.txt files (`Connection refused`); these were retrieval failures, not explicit disallow rules, and no page requests were made. All four Pendo URLs returned HTTP 200 and were saved with original bodies and capture metadata; their final URLs match their requested URLs, with no redirects observed. No explicit robots disallow or ordinary page HTTP failure occurred in this batch. The existing CLI has no help parser: inspection showed the probe ignores CLI arguments and uses its `PAGES` constant; invoking `--help` attempted to create a run directory and stopped on the sandbox's read-only local-data path before any network request. The extractor has one optional positional capture-directory argument and no help parser; its help flag was not invoked because it would be treated as that path.

**Capture and extraction:** Capture directory: `~/.local/share/geo-product-source-pilot/run-20261204T051518.977671Z/` (four successful Pendo bodies and metadata; 11 skipped metadata records). Extraction directory: `~/.local/share/geo-product-source-pilot/extraction-run-20261204T051542.221820Z/`; `vendor_page_text.jsonl` contains four Pendo records, 382 blocks and 38,011 extracted characters total. Per page: Feature heatmap 48 blocks / 5,407 characters; A/B testing with guides 124 / 10,983; Guides product and plan differences 75 / 3,168; View and manage tagged Features 135 / 18,453. JSONL SHA-256: `4a1650534aff7e9e73455731896140a1e3b7c681971de5d4780d5de79511c617`.

**Validation:** For each successful capture, response body byte length and SHA-256 matched its capture metadata. Each extracted record matched the capture's requested URL, final URL, UTC collection timestamp and original HTML SHA-256; all four checks passed with zero provenance errors. All 15 URLs have a recorded outcome. `python scripts/validate_evidence_record_schema.py` passed the eight embedded examples. `python -m unittest discover -s collector/tests -v` passed all 30 existing tests. `git diff --check` passed. No dependencies were unavailable.

**Files changed:** Only `docs/development/CODEX_TASK_LOG.md` was changed by this task. Existing workspace changes in vendor-source snapshots and assessment/evidence artifacts were left untouched. No assessment JSON or evidence records were modified. No commit or push was made.

**Remaining work:** The 11 Amplitude/PostHog URLs remain uncollected because robots.txt retrieval failed. Per the instruction not to retry through alternative methods, they are recorded for a later decision.

**Related history:** No commit or PR; not requested.

## Task 12 — Resolve Pendo capability Unknowns using captured evidence

**Date:** 2026-12-04<br>
**Prompt source:** Current Codex conversation; exact instructions copied from the active session record.
**Status:** Completed after evidence and assessment validation.

### Original instructions (verbatim)

> # Task 12 — Resolve Pendo capability Unknowns using captured evidence
>
> ## Objective
>
> Use the four supplementary Pendo pages captured and extracted in Task 11 to investigate and, where evidence permits, resolve these three Pendo capability assessments:
>
> 1. `heatmaps`
> 2. `ab_testing`
> 3. `feature_flags`
>
> Use the existing evidence schema, assessment structure and local extraction provenance. Do not collect additional pages or redesign any tooling.
>
> ## Source material
>
> Capture run:
>
> `~/.local/share/geo-product-source-pilot/run-20261204T051518.977671Z/`
>
> Extraction JSONL:
>
> `~/.local/share/geo-product-source-pilot/extraction-run-20261204T051542.221820Z/vendor_page_text.jsonl`
>
> Extraction SHA-256:
>
> `4a1650534aff7e9e73455731896140a1e3b7c681971de5d4780d5de79511c617`
>
> The four captured pages:
>
> 1. https://support.pendo.io/hc/en-us/articles/360031950372-Feature-heatmap
> 2. https://support.pendo.io/hc/en-us/articles/37754430083611-A-B-testing-with-guides
> 3. https://support.pendo.io/hc/en-us/articles/40690798780827-Understand-the-Guides-product-and-plan-differences
> 4. https://support.pendo.io/hc/en-us/articles/27370731453083-View-and-manage-tagged-Features
>
> ## Required investigation
>
> ### 1. Heatmaps
>
> Inspect the Feature heatmap documentation and any directly relevant blocks from the other captured pages.
>
> Determine:
>
> - What the Pendo Feature heatmap actually visualizes.
> - Whether it visualizes interaction locations or primarily feature-level engagement.
> - Whether it is available on web, mobile, or both.
> - Whether it depends on tagging, Visual Design Studio, Replay or a particular plan.
> - Whether the evidence supports Full, Partial or Unknown under the existing capability definition.
>
> Do not assume that a feature heatmap is equivalent to clickmaps, scrollmaps or other conventional heatmap types.
>
> ### 2. A/B testing
>
> Inspect both A/B testing with guides and Guides product/plan differences.
>
> Determine:
>
> - Whether Pendo supports A/B testing of guide experiences.
> - Whether the capability is limited to Guides Pro or another subscription.
> - Whether the documentation establishes general product experimentation, such as testing product features or application variants.
> - Whether guide-level A/B testing qualifies as Partial under the existing capability definition, or whether the evidence is insufficient to classify general A/B testing.
>
> Clearly distinguish guide experimentation from general product experimentation.
>
> ### 3. Feature flags
>
> Inspect View and manage tagged Features.
>
> Determine:
>
> - Whether Pendo creates, manages, targets, rolls out or disables feature flags.
> - Whether it only tracks tagged feature usage.
> - Whether the page provides affirmative evidence about native flag-management capability.
>
> Do not infer native feature flags from feature tagging or analytics.
>
> The Optimizely integration may be mentioned as external context only if the existing evidence records contain a traceable source for it. Do not create evidence from an uncaptured web page.
>
> Do not assign `None` merely because these pages do not document a capability. Use `Unknown` when the available evidence cannot establish absence or presence.
>
> ## Evidence record requirements
>
> 1. Read `docs/research/EVIDENCE_RECORD_SCHEMA.md` and the existing Pendo evidence records before editing.
> 2. Inspect the extraction JSONL and identify the exact relevant block indexes for each observation.
> 3. Create evidence records in `docs/research/evidence_records/pendo.jsonl`.
> 4. Preserve the extraction run ID, extractor name/version as declared, output filename, JSONL SHA-256, source ID, source URL, capture timestamp, final URL and original HTML SHA-256.
> 5. Use the exact block indexes and contextual metadata from the extraction output.
> 6. Distinguish support, limitation, dependency and context observations.
> 7. Keep product scope, plan conditions and unresolved questions explicit.
> 8. Do not invent missing source details or cite web-search results as captured evidence.
> 9. Preserve every existing evidence record and ID. Do not rewrite or renumber existing records.
> 10. Do not add evidence that is merely a duplicate of an existing record unless the new source materially adds information.
>
> ## Assessment update requirements
>
> Update only these three entries in `docs/research/assessments/pendo.json`.
>
> For each entry:
>
> - Apply the existing Full, Partial, None and Unknown definitions.
> - Preserve the distinction between a capability's existence and its plan availability.
> - A paid-plan restriction alone does not make support Partial.
> - Use Partial only where the documented capability is meaningfully narrower than the comparison definition.
> - Do not treat third-party integrations as native Pendo capabilities.
> - Link the new evidence record IDs.
> - Keep explanations concise and specific.
> - Retain unresolved questions wherever the evidence remains incomplete.
>
> Leave all other Pendo assessments unchanged.
>
> Do not modify the eight previously identified unreferenced Pendo Free-plan evidence records or attempt to resolve that separate reference issue in this task.
>
> ## Scope restrictions
>
> - Do not collect more URLs.
> - Do not retry Amplitude or PostHog.
> - Do not modify any other vendor's assessments or evidence records.
> - Do not change the evidence schema, schema examples, validator, collector, extractor or tests.
> - Do not introduce dependencies or new tooling.
> - Do not commit or push.
>
> ## Validation
>
> After the updates:
>
> 1. Validate all JSON files.
> 2. Validate every Pendo evidence JSONL record against the existing schema and cross-field requirements, using the existing validator or an appropriate existing validation path.
> 3. Check that all assessment evidence IDs resolve to existing Pendo evidence records.
> 4. Check that all newly added evidence references point to valid block indexes in the specified extraction JSONL.
> 5. Confirm that the other 12 Pendo capabilities are unchanged.
> 6. Run:
>    - `python scripts/validate_evidence_record_schema.py`
>    - `python -m unittest discover -s collector/tests -v`
>    - `git diff --check`
> 7. Report any unavailable validation dependency rather than silently skipping it.
>
> ## Mandatory task log requirement
>
> Append this task's exact instructions and verified outcomes chronologically to `docs/development/CODEX_TASK_LOG.md`.
>
> Preserve all previous entries. Record the exact prompt text, not a reconstructed summary. If this task is resumed, update its existing entry instead of creating a duplicate. Mark it complete only after validation.
>
> ## Final report
>
> Report:
>
> - Findings for heatmaps, A/B testing and feature flags.
> - Final status of each capability and the evidence-based reason.
> - New evidence record IDs and exact extraction block references.
> - Any unresolved questions.
> - Validation results.
> - Repository files changed.
> - Confirmation that all other Pendo assessments and existing evidence records were preserved.
> - Confirmation that no commit or push was made.

**Scope and constraints:** Used only the four Task 11 Pendo pages, their local capture metadata and the specified extraction JSONL. Added no dependencies or tools. No pages were fetched, and no other vendor’s assessment/evidence was touched.

**Outcome:** Appended five records to `docs/research/evidence_records/pendo.jsonl`; existing records and IDs were preserved. Updated only `heatmaps`, `ab_testing`, and `feature_flags` in `docs/research/assessments/pendo.json`. Heatmaps is **Partial**: the source documents a Visual Design Studio overlay that colors tagged/suggested web Features by relative click engagement and explicitly says mobile is unsupported; it does not establish conventional click-location or scroll heatmaps. Guide A/B testing is **Partial**: Pendo documents controlled guide-versus-guide/no-guide tests, but that narrower Guides experience capability does not establish general application/product experimentation. Guide testing requires Guides Pro and Guide Creator or Content Editor permission; the Guides plan comparison says guide A/B experiments are excluded from Guides and included with Guides Pro. Feature flags remains **Unknown**: the tagged-Features source describes UI tagging and usage metrics, not flag creation, targeting, rollout or disabling; this is not evidence of absence.

New evidence IDs and exact block references (zero-based):

| Evidence record ID | Source page | Block indexes |
|---|---|---|
| `ev-pendo-heatmaps-feature-engagement-001` | Feature heatmap | 2, 5, 6, 7, 18, 26, 28, 29, 30, 31, 32, 33 |
| `ev-pendo-heatmaps-mobile-limit-001` | Feature heatmap | 3 |
| `ev-pendo-ab-testing-guide-experiments-001` | A/B testing with guides | 2, 4, 9, 12, 13, 15, 42, 44, 45, 46, 47, 53, 55, 105, 106, 115 |
| `ev-pendo-ab-testing-guides-pro-restriction-001` | Guides product/plan differences | 40, 41, 42, 74 |
| `ev-pendo-feature-flags-tagging-context-001` | View/manage tagged Features | 2, 3, 41, 49, 53, 65, 91 |

All records identify extraction run `extraction-run-20261204T051542.221820Z`, extractor `collector/src/extract_vendor_page_text.py` (version undeclared/null), output `vendor_page_text.jsonl`, and SHA-256 `4a1650534aff7e9e73455731896140a1e3b7c681971de5d4780d5de79511c617`, along with the corresponding capture source IDs, URLs, timestamps and HTML hashes.

**Remaining questions:** Does the comparison’s heatmap definition require interaction-location or scroll visualization beyond feature-level engagement? Does Pendo offer general product/application experimentation beyond guide experiences? Does Pendo provide native feature-flag management or only tagged-feature analytics? No external Optimizely evidence was introduced.

**Validation:** All assessment JSON files parsed. All 29 Pendo evidence records validated against the existing Draft 2020-12 schema, source capture metadata and original-body hashes, extraction JSONL hash/source IDs, block types/scopes/ancestor paths, and nested reference cross-fields; all assessment evidence IDs resolve to the same vendor and capability, with zero errors. The other 12 Pendo assessment objects were compared before/after and were unchanged. `python scripts/validate_evidence_record_schema.py` passed the eight embedded examples. `python -m unittest discover -s collector/tests -v` passed all 30 tests. `git diff --check` passed. No validation dependency was unavailable.

**Files changed:** `docs/research/evidence_records/pendo.jsonl`, `docs/research/assessments/pendo.json`, and this task log. No schema, examples, validator, source-pilot code, other assessments or tests were modified. No commit or push was made.

**Related history:** No commit or PR; not requested.

## Task 13 — Review Mixpanel evidence gaps and capture supplementary official pages

**Date:** 2026-12-04<br>
**Prompt source:** Current Codex conversation; exact instructions copied from the active session record.
**Status:** Completed after a resumed robots-aware capture and extraction; the first attempt skipped all pages when robots.txt retrieval failed.

### Original instructions (verbatim)

> # Task 13 — Review Mixpanel evidence gaps and capture supplementary official pages
>
> ## Objective
>
> Investigate the seven remaining Mixpanel Unknown assessments:
>
> 1. `user_segmentation`
> 2. `session_replay`
> 3. `heatmaps`
> 4. `feature_flags`
> 5. `in_app_guidance_onboarding`
> 6. `surveys_feedback`
> 7. `third_party_data_integration`
>
> First inspect the existing Mixpanel assessment and evidence records. Identify exactly what is already established and what remains unresolved. Then capture a focused set of additional official Mixpanel pages using the existing local collector.
>
> This is a source discovery and capture task only. Do not create evidence records or change assessment statuses.
>
> ## Part 1 — Inspect existing project evidence
>
> Read:
>
> - `docs/research/assessments/mixpanel.json`
> - `docs/research/evidence_records/mixpanel.jsonl`
> - `docs/research/vendor_sources/mixpanel.md`
> - `docs/research/EVIDENCE_RECORD_SCHEMA.md`
> - `docs/research/vendor_sources/README.md`
> - `docs/development/CODEX_TASK_LOG.md`
>
> Also inspect the existing local source-pilot captures and extraction outputs.
>
> For each of the seven Unknowns, summarize:
>
> - Existing evidence record IDs.
> - What those records establish.
> - What remains unresolved.
> - Whether an additional page is genuinely necessary.
> - Which candidate page below is likely to address the gap.
>
> Do not assume that a page is useful merely because its title mentions a capability.
>
> ## Part 2 — Candidate official source pages
>
> Inspect the following candidate URLs. Confirm their relevance and avoid collecting a page if existing local evidence already establishes the same information and there is no material update.
>
> ### Product analytics and segmentation
>
> 1. https://mixpanel.com/platform/product-analytics/
> 2. https://mixpanel.com/best-product-analytics/
>
> Investigate reusable cohorts, user segmentation, behavioral filters, and plan restrictions.
>
> ### Session replay and heatmaps
>
> 3. https://mixpanel.com/platform/session-replay/
>
> Investigate replay recording and playback, supported platforms, heatmap functionality, click data, privacy controls, and plan restrictions.
>
> ### Feature flags and experimentation
>
> 4. https://mixpanel.com/pricing/
>
> Investigate current feature flag and experimentation availability, plan limits, and any separate product or add-on boundaries. Compare with the existing captured pricing source.
>
> ### Data and integration ecosystem
>
> 5. https://mixpanel.com/developer/
> 6. https://mixpanel.com/partners/integrations
>
> Investigate APIs, data ingestion, exports, warehouse connectivity, CDP connections and named third-party integrations.
>
> ### Third-party onboarding and survey products
>
> 7. https://mixpanel.com/partners/integrations/userguiding
> 8. https://mixpanel.com/partners/integrations/product-fruits
> 9. https://mixpanel.com/partners/integrations/sprig
> 10. https://mixpanel.com/partners/integrations/survicate
>
> These pages are specifically intended to clarify whether onboarding, in-app guidance and surveys are native Mixpanel capabilities or third-party products that send interaction and response data into Mixpanel.
>
> Do not classify an integration as a native Mixpanel capability.
>
> ## Part 3 — Collection requirements
>
> 1. Inspect the existing probe and extractor interfaces and CLI help before running them. Do not assume command-line arguments.
> 2. Reuse `collector/src/vendor_page_probe.py` and `collector/src/extract_vendor_page_text.py`.
> 3. Save captures and extraction outputs in the existing local-only source-pilot storage location.
> 4. Respect robots.txt, access restrictions, timeouts and response-size limits.
> 5. Do not bypass robots restrictions, authentication, bot protection or other access controls.
> 6. Do not introduce browser automation or another collection mechanism.
> 7. Record every URL outcome: captured, skipped, blocked, failed or redirected.
> 8. Distinguish robots.txt retrieval failures from explicit disallows and ordinary HTTP failures.
> 9. Extract only successfully captured pages.
> 10. Preserve source URLs, capture timestamps, response metadata and SHA-256 provenance.
> 11. Do not retry blocked pages through alternative methods.
> 12. Do not collect unrelated pages or expand the scope without reporting why.
>
> ## Part 4 — Interpretation boundaries
>
> The research must distinguish:
>
> - Reusable user cohorts and segmentation from one-off filtering.
> - Session replay from heatmaps.
> - Heatmaps from ordinary feature/event reports.
> - Native feature flag management from third-party flag integrations.
> - Native product tours, guides and onboarding from analytics of third-party onboarding tools.
> - Native surveys from survey-response integrations.
> - Data import, event ingestion, export and warehouse synchronization.
> - Native Mixpanel capabilities from separate products, add-ons and partner products.
>
> Do not infer `None` from a missing feature description or an integration directory.
>
> Do not change any assessment status in this task.
>
> ## Part 5 — Acceptance criteria
>
> - All seven existing Unknown assessments have a concise evidence-gap review.
> - Every candidate URL has a recorded outcome, including pages intentionally skipped as redundant.
> - All permitted successful captures are saved locally with metadata.
> - Extraction runs successfully against successful captures.
> - Capture and extraction provenance is checked.
> - Existing assessment and evidence files remain unchanged.
> - Existing collector tests and evidence-schema validator are run if practical.
> - No raw HTML or extracted JSONL is committed.
> - No commit or push.
>
> ## Scope restrictions
>
> - Do not create or modify evidence records.
> - Do not update assessment JSON.
> - Do not modify vendor research snapshots in this task.
> - Do not modify the evidence schema, examples, validator, collector, extractor or tests.
> - Do not modify other vendors' files.
> - Do not introduce dependencies.
> - Do not commit or push.
>
> ## Mandatory task log requirement
>
> Append this task's exact instructions and verified outcomes chronologically to `docs/development/CODEX_TASK_LOG.md`.
>
> Preserve all previous entries. Record the exact prompt text, not a reconstructed summary. If this task is resumed, update its existing entry instead of creating a duplicate. Mark it complete only after verification.
>
> ## Final report
>
> Report:
>
> 1. Existing evidence coverage and precise gaps for all seven Unknowns.
> 2. Candidate URLs reviewed and why each was retained or skipped.
> 3. Collection outcomes by URL.
> 4. Robots.txt results and any restrictions.
> 5. Capture and extraction run directories.
> 6. Extraction counts by page.
> 7. Provenance validation results.
> 8. Tests and validator results.
> 9. Repository files changed.
> 10. Confirmation that assessments and evidence records were not modified.
> 11. Confirmation that no commit or push was made.

**Scope and constraints:** Reviewed all seven Mixpanel assessment rows and their evidence, the schema and vendor research notes, historical local capture/extraction artifacts, and both tool interfaces. Source inspection confirmed neither script implements CLI help; the probe has no safe `--help` and would otherwise run its default batch. I invoked the existing probe with only the ten supplied URLs. The first attempt skipped all ten on robots.txt retrieval failure. On task resumption, I invoked the same probe again (no alternate path after a skip), and it retrieved all ten pages successfully. The existing extractor was run on the successful capture directory. No code, tests, assessments, evidence records, snapshots, schema or validator were modified. No commit or push was made.

**Outcome — existing evidence gaps and captured findings:** `user_segmentation` has `ev-mixpanel-user-segmentation-001` (blocks 2012, 2019), which cites custom events and the Group Analytics paid add-on. The historical pricing extraction also has uncited block 2016: Free users can create cohorts but cannot save them; Growth and Enterprise list behavioral cohorts. The new product analytics page (source `mixpanel_com_platform_product-analytics-08f9478f4842`, blocks 22–26) uses broad cohort/user-group language but does not detail filters or plans. The best-product-analytics page (source `mixpanel_com_best-product-analytics-14d8bff41511`, blocks 6–15) is broad behavior/metric marketing content. Thus additional direct documentation may still be needed for technical behavior, but the historical source already provides a plan distinction not referenced by the existing record.

`session_replay` has `ev-mixpanel-session-replay-001` (blocks 7, 2045, 2051), which establishes pricing availability/retention but not mechanics. The captured session-replay page (source `mixpanel_com_platform_session-replay-9dfcb39ba4d7`) describes recording/reviewing web/app usage and clicks/scrolls (block 2), privacy masking (20), iOS/Android and React Native/Electron support (78), and heatmaps as a separate pattern-viewing step (48–53). It says replay retention defaults to 30 days and Enterprise customers can purchase a Replay add-on for 7–360 days (43). These are captured observations only; no status was assigned.

`heatmaps` has `ev-mixpanel-heatmaps-001` (blocks 8, 2047), which lists heatmaps/clickmaps by plan. The replay page describes heatmaps as visualizing hot spots and dead zones on web pages (49–53); it does not establish scrollmaps or all interaction types/platforms. Pricing lists Heatmaps across plans, but this recapture's extracted text is identical to the historical pricing extraction. `feature_flags` has `ev-mixpanel-feature-flags-001` (blocks 10, 2001, 2080), which establishes availability/limits but not flag lifecycle behavior. Pricing blocks 2080 and 2090 list flags and cohort targeting; group cohort targeting is tied to Group Analytics (2091). More technical flag documentation would be needed to establish targeting, rollout or disabling behavior.

`in_app_guidance_onboarding` and `surveys_feedback` had no prior evidence records. Captured UserGuiding content (source `mixpanel_com_partners_integrations_userguiding-8f544b4da99d`, blocks 9–16) explicitly identifies UserGuiding as the onboarding product and says interaction/survey data is sent into Mixpanel. Product Fruits is listed as a partner; the extracted page has a broad tours/tooltips/feedback heading but little detail (block 9). Captured Sprig content (source `mixpanel_com_partners_integrations_sprig-8be214d45aab`, blocks 11–15) describes Sprig as a survey platform whose responses flow into Mixpanel. Survicate content (source `mixpanel_com_partners_integrations_survicate-1f8932ba2e47`, blocks 11, 14–28) describes survey products and responses sent to Mixpanel as events/properties. These pages establish partner context, not native Mixpanel guidance or survey functionality. `third_party_data_integration` has `ev-mixpanel-third-party-data-integration-001` (block 2009), which cites broad integration categories. The captured partner directory (source `mixpanel_com_partners_integrations-a9ebc9d4330a`, blocks 2–16) describes the integration listing/approval process but its extracted body does not provide a comprehensive connector catalog. The developer URL (source `mixpanel_com_developer-3f68c61591b0`, blocks 0–20) is a broad developer landing page with links to docs/integrations, not concrete API or data-flow documentation. Further targeted official technical docs remain appropriate for those gaps. No assessment status changed and no evidence record was created.

**Candidate URLs and collection outcomes:** The first probe run, `run-20261204T054947.075064Z`, wrote ten metadata records and no bodies; each was skipped because `robots.txt` retrieval failed with `Connection refused` (not an explicit disallow). On resumption, the same ten URLs were attempted with the existing probe in `run-20261204T055623.138053Z`; all returned HTTP 200 and were captured. No page was blocked or failed. The captured URLs were `https://mixpanel.com/platform/product-analytics/`, `https://mixpanel.com/best-product-analytics/`, `https://mixpanel.com/platform/session-replay/`, `https://mixpanel.com/pricing/`, `https://mixpanel.com/developer/`, `https://mixpanel.com/partners/integrations`, `https://mixpanel.com/partners/integrations/userguiding`, `https://mixpanel.com/partners/integrations/product-fruits`, `https://mixpanel.com/partners/integrations/sprig`, and `https://mixpanel.com/partners/integrations/survicate`. The four named partner pages redirected to their `/partners/integrations/partner/{slug}` final URLs; all other URLs retained their requested final URL. The product analytics page is relevant to cohorts; best-product-analytics is lower priority and broad/overlapping. The replay page directly addresses replay and heatmaps. Pricing is the same URL as the historical capture; although its new HTML hash and byte count differ, extracted blocks are exactly identical, so this refreshed body adds no extracted text and was redundant after comparison. The developer page is a broad landing page with little technical detail. The integration directory and four named partner pages address third-party ecosystem and onboarding/survey boundaries. All ten URL outcomes are in their capture metadata.

**Capture, extraction and provenance:** Capture directory: `~/.local/share/geo-product-source-pilot/run-20261204T055623.138053Z/` (10 successful metadata records and 10 bodies). Extraction directory: `~/.local/share/geo-product-source-pilot/extraction-run-20261204T055650.497813Z/`; `vendor_page_text.jsonl` has 10 records, SHA-256 `d4e1d80945b03beb4456486c774389568befb18d6ad0c96f73a7977901c30a11`. Per page: product analytics 71 blocks / 3,278 chars; best-product-analytics 21 / 936; session replay 102 / 7,909; pricing 2,136 / 60,678; developer 21 / 325; integration directory 17 / 818; UserGuiding 19 / 1,478; Product Fruits 14 / 444; Sprig 25 / 1,446; Survicate 31 / 3,588. For every source, extraction requested/final URLs, original collection timestamp and original HTML SHA match the capture metadata; source IDs match deterministic extractor IDs. Each body byte count and SHA-256 match its metadata, and all ten HTTP statuses/content types are preserved. The refreshed pricing body is 3,508,610 bytes with SHA-256 `eedabe30bb733a2f6b5f9f40f2c35ada806635d547dfad1a7aa4d026a0288330`; historical body was 3,506,810 bytes with SHA-256 `5004d395d80e5a663e8f78bf510957c403cf6a8defb134b2e1fe2245a13a857a`, but their extracted text blocks are identical. Assessment hash remains `93ec997892e74db8fe2659ec9f69d74909b2c1add6abdf3c79139cd73e79ea00`; evidence JSONL hash remains `a0390579d6884d8e6c81b5c90f511967599a1acef05da1ed09d43ff84a0452eb`.

**Validation:** `python scripts/validate_evidence_record_schema.py` passed (8 embedded examples). `python -m unittest discover -s collector/tests -v` passed all 30 tests. `git diff --check` passed on the final task-log update. The first manual provenance check used `splitlines()` (which split on a Unicode line separator inside a JSON string) and assumed numbered metadata filenames also named body files; it failed. The corrected check split JSONL on LF, used the extractor URL slug for body filenames, and verified all ten records and body hashes successfully. A first extractor invocation could not write outside the workspace under the sandbox; rerunning the same existing extractor with the required approval succeeded. No dependencies were unavailable.

**Files changed:** Only `docs/development/CODEX_TASK_LOG.md` was changed by Task 13. The previously existing working-tree changes in vendor-source documentation and assessment/evidence artifacts were left untouched. Assessment and evidence files are unchanged. No commit or push was made.

**Access-path limitation:** Before the first probe attempt, a web lookup was used to inspect candidate relevance. This was an alternate page-access path; its results were not treated as local capture evidence or used to change assessment statuses. Subsequent collection used only the existing robots-aware probe. The first probe run skipped due to robots retrieval failure; the resumed run succeeded through the same probe. The local captures and extraction, not the web lookup, are the provenance-checked artifacts for follow-up research.

**Related history:** No commit or PR; not requested.

## Task 14 — Create Mixpanel evidence records and reassess seven Unknown capabilities

**Date:** 2026-12-04<br>
**Prompt source:** Current Codex conversation; exact instructions copied from the active session record.
**Status:** Completed after evidence, assessment and provenance validation.

### Original instructions (verbatim)

> # Task 14 — Create Mixpanel evidence records and reassess seven Unknown capabilities
>
> ## Objective
>
> Use the successful Task 13 source captures and extraction output, together with existing Mixpanel evidence, to create traceable evidence records and reassess the seven currently Unknown Mixpanel capabilities.
>
> Capabilities:
>
> 1. `user_segmentation`
> 2. `session_replay`
> 3. `heatmaps`
> 4. `feature_flags`
> 5. `in_app_guidance_onboarding`
> 6. `surveys_feedback`
> 7. `third_party_data_integration`
>
> This task includes both evidence creation and reassessment. Preserve the existing evidence methodology, product boundaries and support-status definitions.
>
> ## Source material
>
> ### New Task 13 extraction
>
> Capture directory:
>
> `~/.local/share/geo-product-source-pilot/run-20261204T055623.138053Z/`
>
> Extraction JSONL:
>
> `~/.local/share/geo-product-source-pilot/extraction-run-20261204T055650.497813Z/vendor_page_text.jsonl`
>
> Extraction run ID:
>
> `extraction-run-20261204T055650.497813Z`
>
> Extraction JSONL SHA-256:
>
> `d4e1d80945b03beb4456486c774389568befb18d6ad0c96f73a7977901c30a11`
>
> The extraction contains ten records:
>
> - Product Analytics
> - Best Product Analytics
> - Session Replay
> - Pricing refresh
> - Developer
> - Partner integrations directory
> - UserGuiding integration
> - Product Fruits integration
> - Sprig integration
> - Survicate integration
>
> ### Existing historical Mixpanel pricing capture
>
> Also inspect and reuse the original Mixpanel pricing capture and extraction from the December 3 source pilot.
>
> The historical pricing extraction contains 2,136 blocks and 60,678 characters. Its block 2016 is particularly relevant to user segmentation:
>
> - Free users can create but not save cohorts.
> - Growth and Enterprise list behavioral cohorts.
>
> Verify the exact content and provenance locally before citing it. Do not rely on this summary alone.
>
> The Task 13 pricing refresh produced identical extracted blocks to the historical pricing capture despite a different HTML hash. Prefer the historical capture for existing block references. Do not create redundant evidence records from the refreshed pricing capture unless it contains materially different information.
>
> ### Existing project files
>
> Read before editing:
>
> - `docs/research/EVIDENCE_RECORD_SCHEMA.md`
> - `docs/research/assessments/mixpanel.json`
> - `docs/research/evidence_records/mixpanel.jsonl`
> - `docs/research/vendor_sources/mixpanel.md`
> - `docs/research/vendor_sources/README.md`
> - `docs/development/CODEX_TASK_LOG.md`
>
> Do not change the evidence schema or validator.
>
> ## Part 1 — Evidence investigation
>
> Inspect all relevant extracted blocks from the new Task 13 extraction and the historical pricing extraction.
>
> For each capability, identify the exact source observations and distinguish support, limitation, dependency and context.
>
> ### 1. User segmentation
>
> Investigate:
>
> - Reusable user cohorts.
> - Behavioral cohort definitions and filters.
> - Whether cohorts can be saved, reused or shared.
> - Differences between Free, Growth and Enterprise.
> - Group Analytics add-on boundaries.
> - Cohort targeting versus analytics segmentation.
>
> The historical pricing block 2016 must be investigated and cited if its content is confirmed.
>
> Do not equate one-off filtering or custom events with reusable segmentation.
>
> ### 2. Session replay
>
> Investigate:
>
> - Session recording and playback.
> - Web and mobile platform support.
> - User interaction and event context.
> - Masking and privacy controls.
> - Replay quotas, retention and plan restrictions.
> - Dependencies on other products or add-ons.
>
> Use the new Session Replay page and existing pricing evidence.
>
> ### 3. Heatmaps
>
> Investigate:
>
> - What the heatmap visualizes.
> - Clickmaps, hot spots, dead zones or other interaction types.
> - Supported platforms.
> - Relationship to Session Replay.
> - Plan and usage restrictions.
>
> Do not equate heatmaps with ordinary feature or event reports.
>
> ### 4. Feature flags
>
> Investigate:
>
> - Flag creation and management.
> - Targeting and cohort conditions.
> - Rollouts and gradual release.
> - Disabling or rollback capabilities.
> - Plan limits and Group Analytics dependencies.
> - Whether the available source material establishes actual flag-management behavior or merely lists the feature.
>
> Do not infer full flag functionality from its presence in a pricing matrix.
>
> ### 5. In-app guidance and onboarding
>
> Investigate:
>
> - Whether Mixpanel itself provides product tours, guides, walkthroughs, contextual tooltips or onboarding.
> - Whether UserGuiding and Product Fruits are separate third-party products.
> - What those integrations actually exchange with Mixpanel.
> - Whether integration evidence establishes only data connectivity rather than native functionality.
>
> Do not classify partner capabilities as native Mixpanel functionality.
>
> ### 6. Surveys and feedback
>
> Investigate:
>
> - Whether Mixpanel provides native surveys, NPS, feedback collection or in-app questionnaires.
> - Whether Sprig and Survicate are separate third-party products.
> - What data their integrations send to Mixpanel.
> - Whether any evidence establishes native survey creation or response collection.
>
> Do not treat a survey integration as proof of native surveys.
>
> ### 7. Third-party data integration
>
> Investigate:
>
> - Named integration partners.
> - Data import and ingestion.
> - Event forwarding and export.
> - Warehouse and cloud integrations.
> - Direction of data movement.
> - Any clearly documented product, plan or add-on dependencies.
>
> Distinguish a partner directory listing from technical evidence of an operational data flow. Do not claim comprehensive connector coverage from a few examples.
>
> ## Part 2 — Create evidence records
>
> Append evidence records to:
>
> `docs/research/evidence_records/mixpanel.jsonl`
>
> Requirements:
>
> 1. Follow the existing evidence schema exactly.
> 2. Preserve all existing evidence records and IDs.
> 3. Use unique, descriptive evidence record IDs.
> 4. Cite exact extraction block indexes, block types, scope, ancestor paths, groups and responsive context as available.
> 5. Preserve complete source provenance:
>    - source ID
>    - source title
>    - requested and final URLs
>    - capture timestamp
>    - page update date where explicitly available
>    - original HTML SHA-256
>    - extraction run ID
>    - extractor name and version as declared
>    - extraction output filename
>    - extraction JSONL SHA-256
> 6. Use the historical pricing capture's own extraction provenance for historical pricing block references.
> 7. Do not mix block indexes from different extraction runs.
> 8. Distinguish support, limitation, dependency and context observations.
> 9. Make product scope, plan conditions, dependencies and unresolved questions explicit.
> 10. Avoid redundant records when an existing record already establishes the same observation. Add new records when they provide materially new information or clarify an existing observation.
> 11. Do not cite web-search results or uncaptured pages as evidence.
> 12. Do not alter existing evidence record content or renumber existing IDs.
>
> Partner integration records must explicitly identify the partner as a third-party product and describe only what the captured source establishes.
>
> ## Part 3 — Reassess the seven capabilities
>
> Update only the seven corresponding entries in:
>
> `docs/research/assessments/mixpanel.json`
>
> Apply the established definitions:
>
> - **Full:** Mixpanel directly supports the capability as defined.
> - **Partial:** Mixpanel supports some, but not all, of the capability or has a meaningful functional limitation.
> - **None:** Affirmative evidence confirms the capability is absent within the defined product boundary and source scope.
> - **Unknown:** Available evidence is insufficient, ambiguous or conflicting.
>
> Important rules:
>
> - A paid-plan restriction alone does not make support Partial.
> - Preserve actual vendor plan names.
> - Distinguish native Mixpanel capabilities from third-party integrations.
> - Distinguish first-party modules, separately sold products and add-ons.
> - Do not infer None from missing documentation.
> - Do not infer Full from a pricing-page feature label alone when functional evidence is needed.
> - Do not infer Partial merely because documentation is incomplete.
> - Keep explanations concise and specific.
> - Link all supporting evidence record IDs.
> - Preserve unresolved questions wherever appropriate.
> - Do not change the other eight Mixpanel capabilities.
>
> ## Part 4 — Validation
>
> After making changes:
>
> 1. Validate all assessment JSON files.
> 2. Validate every Mixpanel evidence record against the existing schema and cross-field requirements.
> 3. Confirm all assessment evidence IDs resolve to existing Mixpanel evidence records.
> 4. Confirm every new extraction reference points to a valid block in the correct extraction JSONL.
> 5. Verify source metadata, HTML hashes, extraction run IDs and JSONL hashes.
> 6. Check that all seven targeted assessment entries were reviewed.
> 7. Confirm the other eight Mixpanel assessment entries are unchanged.
> 8. Confirm all pre-existing Mixpanel evidence records remain unchanged.
> 9. Run:
>    - `python scripts/validate_evidence_record_schema.py`
>    - `python -m unittest discover -s collector/tests -v`
>    - `git diff --check`
> 10. Report unavailable dependencies or validation limitations explicitly.
>
> ## Scope restrictions
>
> - Do not collect any additional pages.
> - Do not retry network requests.
> - Do not modify other vendors' assessment or evidence files.
> - Do not modify vendor research snapshots.
> - Do not modify the evidence schema, examples, validator, collector, extractor or tests.
> - Do not introduce dependencies or new tooling.
> - Do not commit or push.
> - Preserve unrelated pre-existing workspace changes.
>
> ## Mandatory task log requirement
>
> Append this task's exact instructions and verified outcomes chronologically to `docs/development/CODEX_TASK_LOG.md`.
>
> Preserve all previous entries. Record the exact prompt text, not a reconstructed summary. If this task is resumed, update its existing entry rather than creating a duplicate. Mark it complete only after verification.
>
> ## Final report
>
> Report:
>
> 1. Findings and final statuses for all seven capabilities.
> 2. New evidence record IDs and exact extraction block references.
> 3. Source and extraction provenance for each new record.
> 4. Which questions remain unresolved and why.
> 5. Any partner-product or add-on boundaries identified.
> 6. Validation and test results.
> 7. Files changed.
> 8. Confirmation that the other eight Mixpanel assessments and all existing evidence records were preserved.
> 9. Confirmation that no additional collection occurred and no commit or push was made.

**Scope and constraints:** Used only the specified Task 13 capture/extraction runs, historical December 3 Mixpanel pricing capture/extraction and existing project records. Added 17 Mixpanel evidence observations and updated only the seven targeted assessment objects. No page collection or network request was made; no schema, validator, collector, extractor, tests, other vendor files or source snapshots were modified. No dependencies were added. No commit or push was made.

**Outcome:** Added 17 evidence records (one limitation, two dependency, eight support and six context records) to `docs/research/evidence_records/mixpanel.jsonl`. Updated only the seven requested assessment entries. Final statuses for those seven: Full — `user_segmentation`, `session_replay`, `heatmaps`, `third_party_data_integration`; Unknown — `feature_flags`, `in_app_guidance_onboarding`, `surveys_feedback`. Across all 15 Mixpanel capabilities: 12 Full, 3 Unknown, 0 Partial, 0 None. Free users can create but not save behavioral cohorts; Growth and Enterprise list them as available. Group Analytics remains a paid add-on for group-level analysis/targeting. Replay behavior, supported platforms and default masking are established; extended Enterprise retention requires the Session Replay add-on. Heatmaps are described as web-page hot spots/dead zones, but exact interaction types and mobile availability remain open. Feature flag lifecycle behavior is not established despite plan limits and cohort targeting. Partner pages show third-party onboarding/survey products and inbound data flows, not native Mixpanel guidance or surveys. Third-party integration is Full only for the demonstrated Mixpanel ecosystem/data-flow scope; no comprehensive catalog is claimed.

**New evidence IDs and references:** Historical pricing run `extraction-run-20261203T175819.688128Z`: `ev-mixpanel-cohort-plan-availability-002` [2016]; `ev-mixpanel-feature-flag-cohort-targeting-boundary-001` [2079, 2090, 2091]. Task 13 run `extraction-run-20261204T055650.497813Z`: `ev-mixpanel-session-replay-workflow-001` [2, 15, 25]; `ev-mixpanel-session-replay-platforms-001` [78]; `ev-mixpanel-session-replay-privacy-001` [80]; `ev-mixpanel-session-replay-retention-addon-001` [43]; `ev-mixpanel-heatmaps-web-visualization-001` [9, 49]; `ev-mixpanel-heatmaps-usage-inclusion-001` [85]; `ev-mixpanel-userguiding-onboarding-partner-001` [9, 10, 12, 14, 15]; `ev-mixpanel-product-fruits-onboarding-partner-001` [2, 3, 4, 7, 9, 10, 12]; `ev-mixpanel-sprig-survey-partner-001` [11, 12, 14, 15]; `ev-mixpanel-survicate-survey-partner-001` [11, 14, 22, 24]; `ev-mixpanel-partner-directory-process-001` [3, 5, 7, 9, 12, 14, 16]; `ev-mixpanel-userguiding-data-flow-001` [4, 12, 14, 16]; `ev-mixpanel-product-fruits-data-flow-context-001` [3, 4, 5]; `ev-mixpanel-sprig-data-flow-001` [15]; `ev-mixpanel-survicate-data-flow-001` [14, 22]. All records preserve exact source IDs, titles, requested/final URLs, capture timestamps, original HTML hashes, extraction run IDs, extractor name/version declaration, output filename and JSONL hash. The extractor declares no version, so `extractor_version` is null. No page update date was present in the capture metadata; `page_updated_at` is null.

**Unresolved questions:** Feature flag creation, rollout, disable/rollback and detailed targeting; native Mixpanel onboarding/guidance; native Mixpanel survey creation/response collection; detailed cohort filters/sharing; heatmap interaction types/mobile availability; and connector breadth, technical data direction and partner-specific plan restrictions beyond the captured examples. No absence was inferred from silence.

**Validation:** All four assessment JSON files parsed and contain 15 unique capabilities. All 30 Mixpanel evidence records validated against the embedded Draft 2020-12 schema with the existing format checker and cross-field reference checker; all assessment evidence IDs resolve to the correct Mixpanel capability record. Every new block index, block type, semantic scope, ancestor path and source-specific extraction artifact was checked. Original HTML byte counts/hashes, capture metadata, requested/final URLs, timestamps, source IDs and JSONL hashes were verified against the exact local artifacts. The other eight Mixpanel assessment rows match the values recorded during initial inspection. Existing Mixpanel evidence JSONL was append-only; its pre-existing byte prefix and IDs were preserved. `python scripts/validate_evidence_record_schema.py` passed all eight embedded examples. `python -m unittest discover -s collector/tests -v` passed all 30 tests. `git diff --check` passed. No validation dependency was unavailable.

**Files changed:** `docs/research/evidence_records/mixpanel.jsonl`, `docs/research/assessments/mixpanel.json`, and this task log. No other assessment/evidence files, research snapshots, schema, validator, collector, extractor or tests changed. No additional collection occurred and no commit or push was made.

**Related history:** No commit or PR; not requested.

## Task 15 — Pendo feature flags evidence-gap review and reassessment

**Date:** 2026-12-04<br>
**Prompt source:** Current Codex conversation; exact instructions copied from the active session record.
**Status:** Completed after the official integration article was captured and validated.

### Original instructions (verbatim)

> # Task 15 — Pendo feature flags evidence-gap review and reassessment
>
> ## Objective
>
> Investigate Pendo's remaining Unknown capability, `feature_flags`, using existing official source captures and evidence.
>
> Determine whether Pendo natively provides feature flag functionality, whether it relies on third-party integrations, or whether the available evidence remains insufficient.
>
> Reassess only `feature_flags` in the Pendo assessment file.
>
> ## Part 1 — Inspect existing project state
>
> Read:
>
> - `docs/research/EVIDENCE_RECORD_SCHEMA.md`
> - `docs/research/assessments/pendo.json`
> - `docs/research/evidence_records/pendo.jsonl`
> - `docs/research/vendor_sources/pendo.md`
> - `docs/research/vendor_sources/README.md`
> - `docs/development/CODEX_TASK_LOG.md`
>
> Inspect the existing Pendo source captures and extraction outputs, especially Task 11:
>
> Capture directory:
>
> `~/.local/share/geo-product-source-pilot/run-20261204T051518.977671Z/`
>
> Extraction JSONL:
>
> `~/.local/share/geo-product-source-pilot/extraction-run-20261204T051542.221820Z/vendor_page_text.jsonl`
>
> Extraction run ID:
>
> `extraction-run-20261204T051542.221820Z`
>
> Extraction JSONL SHA-256:
>
> `4a1650534aff7e9e73455731896140a1e3b7c681971de5d4780d5de79511c617`
>
> Relevant existing pages include:
>
> - Feature heatmap
> - A/B testing with guides
> - Guides product and plan differences
> - View and manage tagged Features
>
> Also inspect the earlier Pendo product-tour source capture and evidence records.
>
> ## Part 2 — Investigate native feature flag functionality
>
> The capability definition is:
>
> Feature flags allow teams to control access to product features, including gradual rollout and controlled feature availability.
>
> Investigate the following:
>
> 1. Does Pendo provide native feature flag creation and management?
> 2. Can users target flags by user, account, segment or other conditions?
> 3. Does Pendo support gradual or percentage-based rollout?
> 4. Can users enable, disable or roll back a feature?
> 5. Does Pendo provide feature-flag evaluation or SDK functionality?
> 6. Are these capabilities included in Pendo's own product or dependent on another product, module, subscription or integration?
> 7. Does Pendo integrate with third-party feature flag or experimentation platforms?
> 8. If integrations exist, what functionality is provided by Pendo versus the external platform?
>
> ### Existing research lead
>
> An official Pendo support article was identified as a possible source:
>
> `https://support.pendo.io/hc/en-us/articles/360043325411-Optimizely-Full-Stack-Use-Pendo-Segments-in-Feature-Flags-and-Experimentation`
>
> Treat this as a research lead, not captured evidence. It may establish an integration with Optimizely, but an integration alone does not prove that Pendo natively manages feature flags.
>
> Check whether the existing local collector can retrieve this page using its normal robots-aware process. If collection is permitted and successful, extract it using the existing extractor.
>
> You may identify additional official Pendo documentation if needed, but do not use search snippets or uncaptured pages as evidence.
>
> ## Part 3 — Evidence and interpretation rules
>
> Use the established evidence definitions:
>
> - **Full:** Pendo directly supports feature flags as defined.
> - **Partial:** Pendo provides some meaningful native flag functionality but lacks an important part of the defined capability.
> - **None:** Affirmative evidence confirms Pendo does not provide the capability within the defined product boundary and source scope.
> - **Unknown:** Available evidence is insufficient, ambiguous or conflicting.
>
> Important:
>
> - A third-party integration is not native Pendo feature flag functionality.
> - Do not classify the capability as Full merely because Pendo can send segments to Optimizely.
> - Do not classify it as None merely because native flag functionality was not found in existing documentation.
> - Distinguish Pendo's feature tagging and analytics from feature flag management.
> - Distinguish guide A/B testing from application feature experimentation.
> - Preserve product, module and subscription boundaries.
> - If evidence only establishes integration with an external flag platform, record that as context or dependency evidence and retain Unknown unless affirmative evidence supports a different classification.
>
> ## Part 4 — Create evidence records if justified
>
> If existing records do not adequately document the findings, append new records to:
>
> `docs/research/evidence_records/pendo.jsonl`
>
> Requirements:
>
> 1. Preserve all existing records and IDs.
> 2. Use unique descriptive evidence IDs.
> 3. Follow the existing evidence schema exactly.
> 4. Cite exact extracted block indexes and block context.
> 5. Include complete source and extraction provenance.
> 6. Keep each extraction run's block-index namespace separate.
> 7. Distinguish support, limitation, dependency and context evidence.
> 8. Identify third-party products explicitly.
> 9. Do not create redundant records.
> 10. Do not cite uncaptured sources.
>
> If no additional source capture is needed, do not collect pages just to create new records. Existing evidence may be sufficient to retain Unknown.
>
> ## Part 5 — Reassess Pendo
>
> Update only `feature_flags` in:
>
> `docs/research/assessments/pendo.json`
>
> Preserve the other 14 capability entries exactly, including the existing Partial statuses for heatmaps and A/B testing.
>
> The updated entry must:
>
> - State the final support status.
> - Explain the evidence and product boundary concisely.
> - Reference the relevant evidence record IDs.
> - Preserve unresolved questions if status remains Unknown.
>
> Do not change other vendors' files.
>
> ## Part 6 — Validation
>
> Verify:
>
> 1. All four assessment JSON files parse and contain 15 unique capabilities.
> 2. Every Pendo evidence record passes the existing schema and cross-field validation.
> 3. Every Pendo assessment evidence ID resolves to a Pendo evidence record.
> 4. Every new block reference exists in the correct extraction artifact.
> 5. Source metadata, capture timestamps, HTML hashes and extraction JSONL hashes match.
> 6. The other 14 Pendo assessment entries are unchanged.
> 7. All pre-existing Pendo evidence records remain unchanged.
> 8. No other vendor assessment or evidence file changed.
>
> Run:
>
> - `python scripts/validate_evidence_record_schema.py`
> - `python -m unittest discover -s collector/tests -v`
> - `git diff --check`
>
> Report unavailable dependencies or verification limitations explicitly.
>
> ## Scope restrictions
>
> - Focus only on Pendo `feature_flags`.
> - Do not revisit the heatmaps or A/B testing assessments.
> - Do not modify the evidence schema, validator, collector, extractor or tests.
> - Do not introduce new dependencies or tooling.
> - Do not perform broad vendor research.
> - Do not use alternate retrieval methods or bypass access restrictions.
> - Do not commit or push.
> - Preserve unrelated pre-existing workspace changes.
>
> ## Mandatory task log requirement
>
> Append this task's exact instructions and verified outcomes chronologically to `docs/development/CODEX_TASK_LOG.md`.
>
> Preserve previous entries. Record the exact prompt text, not a reconstructed summary. If this task is resumed, update its existing entry rather than creating a duplicate. Mark it complete only after verification.
>
> ## Final report
>
> Report:
>
> 1. Pendo's final `feature_flags` status and reasoning.
> 2. New evidence record IDs and block references, if any.
> 3. Source and extraction provenance.
> 4. Native functionality versus third-party integration findings.
> 5. Remaining unknowns and limitations.
> 6. Validation and test results.
> 7. Files changed.
> 8. Confirmation that the other 14 Pendo assessments and existing evidence records were preserved.
> 9. Whether any additional page collection occurred.
> 10. Confirmation that no commit or push was made.

**Scope and constraints:** Reviewed the specified Pendo assessments/evidence, source notes, Task 11 capture/extraction, and original product-tour capture/evidence. Used the existing robots-aware probe once for only the supplied Optimizely article; it was permitted and returned HTTP 200. Extracted only that capture with the existing extractor. No additional pages, alternate retrieval paths, dependencies or tooling were used. No schema, validator, collector, extractor, tests, vendor snapshots or other vendor files were modified. No commit or push was made.

**Outcome:** Appended `ev-pendo-optimizely-feature-flag-dependency-001` to `docs/research/evidence_records/pendo.jsonl` and updated only the Pendo `feature_flags` assessment entry. The status remains **Unknown**. The article documents a third-party workflow: Pendo Segments and Visitor Reports provide audience data; Optimizely Full Stack/Rollouts evaluates the audience and controls experiment variations and feature-flag rollout. Pendo can continue measuring feature engagement. This establishes an Optimizely integration and its dependencies, not native Pendo flag creation/management or its absence. Pendo's tagged-Features evidence remains separate: it covers UI-element tagging and click/engagement analytics, not flag control.

**New evidence reference:** `ev-pendo-optimizely-feature-flag-dependency-001` cites Task 15 extraction blocks **3, 5, 6, 9, 10, 11, 13, 15, 16 and 17**. Block 3 describes the joint integration and states the flag is rolled out through Optimizely; blocks 5–6 state the Optimizely account and Pendo API prerequisites; blocks 9–17 describe segment/Visitor Report audiences and Optimizely evaluation/variation handling. The existing `ev-pendo-feature-flags-tagging-context-001` remains unchanged and cites the tagged-Features article blocks 2, 3, 41, 49, 53, 65 and 91.

**Source and extraction provenance:** Capture directory `~/.local/share/geo-product-source-pilot/run-20261204T063205.569955Z/`; extraction JSONL `~/.local/share/geo-product-source-pilot/extraction-run-20261204T063226.185427Z/vendor_page_text.jsonl`. New source ID: `support_pendo_io_hc_en-us_articles_360043325411-Optimizely-Full-Stack-Use-Pendo-Segments-in-Feature-Flags-and-Experimentation-ba017f4f84b6`. Requested and final URL are the supplied Optimizely article URL; HTTP status 200; capture timestamp `2026-12-04T06:32:05.570175+00:00`; page last updated `2024-02-08` as stated in extracted block 1; response 40,481 bytes; original HTML SHA-256 `1ff0d9a1a8ac7ecf8810f0c48ff70f1cc3c60c688c89d1b950400727974f3034`. Extraction run ID `extraction-run-20261204T063226.185427Z`; extractor `collector/src/extract_vendor_page_text.py`, version undeclared/null; output `vendor_page_text.jsonl`, 25 blocks / 3,218 characters; JSONL SHA-256 `ff9b6360db5931e137087be403babec13c9bcb5c2eaa4c1a63f1ef171b3b43bc`. Body size/hash, source metadata, extraction source ID and referenced block context were verified.

**Remaining unknowns:** The article does not say whether Pendo also offers a separate native feature-flag product or SDK, or whether native users/accounts targeting, gradual rollout and disable/rollback are supported independently of Optimizely. Its stated update date is February 2024, so whether this integration guide remains current is also unresolved. No `None` classification was inferred from the missing native product description.

**Validation:** All four assessment JSON files parsed and each has 15 unique capabilities. All 30 Pendo evidence records passed the existing Draft 2020-12 schema and cross-field checks; every assessment evidence ID resolves to the same Pendo capability. Every evidence source/extraction provenance and referenced block context was verified against its local capture and correct extraction artifact. The other 14 Pendo assessment objects were deep-compared before/after the targeted update and are unchanged. The 29 pre-existing Pendo evidence records remain a byte-identical prefix. No other vendor assessment/evidence file was changed. `python scripts/validate_evidence_record_schema.py` passed all eight examples; `python -m unittest discover -s collector/tests -v` passed all 30 tests; `git diff --check` passed. No validation dependencies were unavailable.

**Files changed:** `docs/research/evidence_records/pendo.jsonl`, `docs/research/assessments/pendo.json`, and this task log only. One additional official page was collected and extracted; no other collection occurred. No commit or push was made.

**Related history:** No commit or PR; not requested.

## Future task entry template

Append each new entry after the latest task. Use `unknown` or `not recorded` instead of inferring missing information. If original instructions are unavailable, label the summary **Reconstructed summary — not the original prompt**. Cite the session/event or repository source when available. Do not include unrelated session material or secrets.

```markdown
## Task N — Short task title

**Date:** YYYY-MM-DD, or unknown<br>
**Prompt source:** Session ID/event reference, commit/issue reference, or not recorded.
**Original prompt/instructions:** Paste the recoverable original text verbatim. If unavailable, use **Reconstructed summary — not the original prompt** and summarize without invented wording.

**Scope and constraints:** Important boundaries and explicit exclusions.

**Outcome:** Files or decisions produced and their status.

**Validation:** Commands/checks and results, or not recorded.

**Related history:** Commit, PR, or unknown/not recorded.
```

## Task 16 — PostHog evidence-gap review, supplementary collection and reassessment

**Date:** 2026-12-04<br>
**Prompt source:** Current Codex conversation; original prompt retained below verbatim.
**Status:** Completed. All ten targeted capabilities were reviewed and reassessed; evidence gaps remain where official pages could not be retrieved under the collector's robots-aware process.

### Original prompt (verbatim)

> # Task 16 — PostHog evidence-gap review, supplementary collection and reassessment
>
> ## Objective
>
> Complete the PostHog assessment by investigating its ten currently Unknown capabilities, collecting supplementary official documentation where necessary, creating traceable evidence records and reassessing all ten capabilities.
>
> Capabilities:
>
> 1. `user_segmentation`
> 2. `session_replay`
> 3. `heatmaps`
> 4. `ab_testing`
> 5. `feature_flags`
> 6. `in_app_guidance_onboarding`
> 7. `surveys_feedback`
> 8. `data_export`
> 9. `data_warehouse_integration`
> 10. `third_party_data_integration`
>
> PostHog must be assessed as a complete vendor before moving to Amplitude.
>
> ## Part 1 — Establish current state
>
> Read these files first:
>
> - `docs/research/EVIDENCE_RECORD_SCHEMA.md`
> - `docs/research/assessments/posthog.json`
> - `docs/research/evidence_records/posthog.jsonl`
> - `docs/research/vendor_sources/posthog.md`
> - `docs/research/vendor_sources/README.md`
> - `docs/development/CODEX_TASK_LOG.md`
> - The existing collector and extractor implementations, only as needed to use them correctly.
>
> Inspect existing local PostHog captures and extraction outputs. The December 3 pilot capture and extraction are especially relevant.
>
> Previous supplementary collection attempts in Task 11 failed because the local probe could not retrieve PostHog robots.txt. Do not assume that restriction still exists. Task 13 subsequently demonstrated that the local network issue could resolve for another vendor.
>
> ## Part 2 — Review the ten evidence gaps
>
> For each capability, inspect existing evidence first and identify precisely what is missing.
>
> Investigate these areas:
>
> ### User segmentation
> - Reusable cohorts and audience definitions.
> - Behavioral and property-based segmentation.
> - Saving, reusing and sharing cohorts.
> - Plan restrictions and dependencies.
>
> ### Session replay
> - Recording and playback of user sessions.
> - Web and mobile support.
> - Event context, filtering and user identification.
> - Privacy, masking and retention controls.
> - Plan limits and dependencies.
>
> ### Heatmaps
> - Click, scroll and other interaction heatmaps.
> - Supported platforms and page types.
> - Relationship to session replay and toolbar functionality.
> - Plan and usage restrictions.
>
> ### A/B testing
> - Experiment creation and configuration.
> - Variants, traffic allocation and targeting.
> - Experiment metrics and analysis.
> - Relationship to feature flags.
> - Plan and product dependencies.
>
> ### Feature flags
> - Flag creation and management.
> - User and cohort targeting.
> - Percentage rollouts and gradual release.
> - Evaluation, disabling and rollback.
> - SDKs, APIs, plan restrictions and dependencies.
>
> ### In-app guidance and onboarding
> - Native product tours, walkthroughs, tooltips and contextual guidance.
> - Whether PostHog provides this functionality directly.
> - Relevant integrations or separate products, if any.
>
> ### Surveys and feedback
> - Native survey creation and delivery.
> - Survey types and targeting.
> - Response collection and analysis.
> - APIs, plan restrictions and dependencies.
>
> ### Data export
> - Exporting raw events and analytics data.
> - APIs, downloads and scheduled export.
> - Export formats, limits and plan restrictions.
>
> ### Data warehouse integration
> - Native warehouse destinations and integrations.
> - Export pipelines and synchronization.
> - Supported warehouses and direction of data movement.
> - Add-ons, pricing and dependencies.
>
> ### Third-party data integration
> - External data ingestion and enrichment.
> - CDP, CRM and other integration categories.
> - APIs, connectors and event forwarding.
> - Import versus export direction.
> - Named integrations and plan restrictions.
>
> Do not infer support or absence from documentation silence.
>
> ## Part 3 — Supplementary official source collection
>
> Identify the smallest useful set of official PostHog documentation pages that addresses the gaps.
>
> Existing research leads include:
>
> - `https://posthog.com/docs/data/cohorts`
> - `https://posthog.com/docs/session-replay`
> - `https://posthog.com/docs/experiments`
> - `https://posthog.com/docs/surveys`
> - `https://posthog.com/docs/toolbar/heatmaps`
> - `https://posthog.com/docs/feature-flags`
> - `https://posthog.com/products`
> - `https://posthog.com/docs/experiments/creating-an-experiment`
> - `https://posthog.com/docs/surveys/creating-surveys`
> - `https://posthog.com/pricing`
> - `https://posthog.com/docs/api/scopes`
>
> These are research leads, not captured evidence. Verify their relevance and identify other official documentation only when necessary.
>
> Use the existing robots-aware `vendor_page_probe.py` and `extract_vendor_page_text.py`.
>
> Rules:
>
> 1. Respect robots.txt and the collector's normal access restrictions.
> 2. Do not bypass restrictions or use alternate retrieval methods.
> 3. Do not repeatedly retry a robots.txt retrieval failure.
> 4. Keep captures and extraction output outside Git.
> 5. Preserve timestamps, HTML hashes and extraction provenance.
> 6. Do not collect duplicate pages unnecessarily.
> 7. Record inaccessible pages and gaps clearly.
> 8. If collection fails, continue using existing evidence where possible and retain Unknown where necessary.
>
> ## Part 4 — Create evidence records
>
> Append new records to:
>
> `docs/research/evidence_records/posthog.jsonl`
>
> Requirements:
>
> - Preserve all existing records and IDs.
> - Follow `EVIDENCE_RECORD_SCHEMA.md` exactly.
> - Use unique, descriptive IDs.
> - Cite exact extraction block indexes and context.
> - Include complete source and extraction provenance.
> - Keep block-index namespaces separate by extraction run.
> - Distinguish support, limitation, dependency and context.
> - Record product/module boundaries, plan conditions and unresolved questions.
> - Do not cite uncaptured pages or web-search snippets.
> - Avoid redundant records.
> - Do not treat separate products or third-party integrations as native PostHog functionality.
>
> ## Part 5 — Reassess all ten capabilities
>
> Update only the ten targeted entries in:
>
> `docs/research/assessments/posthog.json`
>
> Use the existing definitions:
>
> - **Full:** directly supports the capability as defined.
> - **Partial:** supports some but not all of it, or has meaningful functional limitations.
> - **None:** affirmative evidence confirms absence within the defined product boundary and scope.
> - **Unknown:** evidence is insufficient, ambiguous or conflicting.
>
> Important:
>
> - Paid-plan restrictions alone do not make a capability Partial.
> - Preserve actual PostHog plan and product names.
> - Distinguish native functionality from add-ons, separate products and integrations.
> - Do not infer None from silence.
> - Do not infer Full from a pricing feature label when functional evidence is needed.
> - Retain Unknown when evidence is insufficient.
> - Keep explanations concise and reference supporting evidence IDs.
> - Preserve unresolved questions.
> - Do not change the other five PostHog assessment entries.
>
> ## Part 6 — Validation
>
> Verify:
>
> 1. All four vendor assessment JSON files parse and contain 15 unique capabilities.
> 2. Every PostHog evidence record passes schema and cross-field validation.
> 3. Every PostHog assessment evidence ID resolves to a record mapped to the same capability.
> 4. Every new extraction block reference exists in the correct extraction artifact.
> 5. Source metadata, capture timestamps, HTML hashes and extraction JSONL hashes match.
> 6. All ten targeted capabilities were reviewed.
> 7. The other five PostHog assessment entries are unchanged.
> 8. All pre-existing PostHog evidence records remain unchanged.
> 9. No other vendor's assessment or evidence file changed.
>
> Run:
>
> - `python scripts/validate_evidence_record_schema.py`
> - `python -m unittest discover -s collector/tests -v`
> - `git diff --check`
>
> Report unavailable dependencies and verification limitations explicitly.
>
> ## Scope restrictions
>
> - Complete PostHog only; do not begin Amplitude.
> - Do not modify the evidence schema, validator, collector, extractor or tests.
> - Do not introduce dependencies or new tooling.
> - Do not commit or push.
> - Preserve unrelated pre-existing workspace changes.
>
> ## Mandatory task log requirement
>
> Append this exact task prompt and verified outcomes chronologically to `docs/development/CODEX_TASK_LOG.md`.
>
> Preserve all previous entries. If this task is resumed, update its existing entry instead of creating a duplicate. Clearly distinguish exact prompt text from reconstructed summaries. Mark the task complete only after validation.
>
> ## Final report
>
> Report:
>
> 1. Final status for all ten capabilities.
> 2. Assessment totals across all 15 PostHog capabilities.
> 3. New evidence IDs and extraction block references.
> 4. Capture and extraction provenance.
> 5. Native functionality versus add-on, separate-product and third-party boundaries.
> 6. Remaining Unknowns and reasons.
> 7. Validation and test results.
> 8. Files changed.
> 9. Confirmation that the other five PostHog entries and existing evidence records were preserved.
> 10. Collection failures or inaccessible pages.
> 11. Confirmation that no commit or push occurred.

### Verified outcomes

**Review and reassessment:** Reviewed all ten targeted capabilities against the December 3 Product Analytics evidence and all retained PostHog supplementary capture/extraction metadata. A fresh robots-aware probe on 2026-12-04 attempted `https://posthog.com/docs/data/cohorts`; robots.txt retrieval failed with DNS resolution error before any page request. Collection stopped after this one fresh failure. Earlier retained batches (2026-12-04 04:23 and 05:15 UTC) also show PostHog robots.txt retrieval failures; no PostHog pages were captured in those batches. Therefore the ten statuses remain Unknown; no absence, support or product-boundary claim was inferred from documentation silence.

**Assessment results:** `user_segmentation`, `session_replay`, `heatmaps`, `ab_testing`, `feature_flags`, `in_app_guidance_onboarding`, `surveys_feedback`, `data_export`, `data_warehouse_integration` and `third_party_data_integration` are Unknown. Across all 15 PostHog capabilities: 5 Full, 0 Partial, 0 None, 10 Unknown. Only these ten rows were updated; the other five assessment objects were deep-compared before and after and remained unchanged. Existing evidence records were preserved as the first eight JSONL lines; one record was appended.

**Evidence added:** `ev-posthog-user-segmentation-properties-context-001` maps to `user_segmentation`, citing extraction run `extraction-run-20261203T175819.688128Z`, block 27 (Product Analytics person/group properties as breakdown dimensions). It is context with insufficient relevance to establish reusable cohorts. The existing mapped records remain: `ev-posthog-session-replay-001` block 2; `ev-posthog-ab-testing-001` block 2; `ev-posthog-feature-flags-001` block 2. These are contextual mentions only. No evidence record was created from inaccessible pages or capture failures.

**Capture and extraction provenance:** The new probe metadata is in `/tmp/geo-product-source-pilot/run-20261204T064434.015142Z/`; one URL was attempted, no page body was captured, and no extraction was run for this failed attempt. The new evidence record reuses the retained December 3 capture for `https://posthog.com/docs/product-analytics`: source ID `posthog_com_docs_product-analytics-f725afa2f475`; captured `2026-12-03T17:23:50.371258+00:00`; original HTML SHA-256 `ad5b5d83975a57837dc81becd1af2e71ba1daaa35ba81b4160ef1ff7df4ace7a`; extraction run `extraction-run-20261203T175819.688128Z`; output `vendor_page_text.jsonl`; extraction JSONL SHA-256 `d6f0039ebb7c6b45033eefad2760b5e81a82caf319c6b53fa1e6e8dbd58a7aa9`. Its single new reference is block 27 in that extraction namespace.

**Product boundaries and open gaps:** The captured source establishes property breakdown dimensions, not reusable cohorts. It mentions related replays, experiment results and flags seen by users, but not their functional workflows. No captured evidence establishes heatmaps, native in-app guidance, surveys, raw data export, warehouse synchronization or named third-party integrations. No add-on, separate-product or third-party boundary can be concluded from inaccessible documentation. No plan restriction was inferred from uncollected pricing material. The targeted assessment entries retain these unresolved questions.

**Validation:** All four assessment JSON files parsed and each contains 15 unique capabilities. All 9 PostHog evidence records passed the existing Draft 2020-12 schema and cross-field checks; every PostHog assessment ID resolves to a record mapped to the same capability. All cited PostHog extraction artifacts matched their JSONL SHA-256; capture metadata, timestamps, HTML hashes, body hashes and cited block indexes were checked against the correct extraction run. `python scripts/validate_evidence_record_schema.py` passed all 8 embedded examples. `python -m unittest discover -s collector/tests -v` passed all 30 tests. `git diff --check` passed. No dependencies were unavailable. No schema, validator, collector, extractor or tests were modified.

**Files changed by Task 16:** `docs/research/evidence_records/posthog.jsonl`, `docs/research/assessments/posthog.json` and this task log. Other pre-existing workspace changes were preserved. No other vendor assessment or evidence file was changed. No commit or push occurred.

## Task 17 — Amplitude evidence-gap review, supplementary collection and reassessment

> **Prompt:** Task 17 — Amplitude evidence-gap review, supplementary collection and reassessment. The full user prompt and its detailed scope are preserved in the conversation; a temporary task-log entry and verified outcomes were saved outside the repository at `/tmp/task17-task-log-entry.md` during concurrent Task 16 work.

### Verified outcomes

Reviewed all eleven targeted capabilities against the retained December 3 Amplitude Product Analytics capture and existing evidence records. The only captured Amplitude page establishes Product Analytics views and related feature-flag usage in Feature Engagement; it does not substantiate the eleven requested feature workflows. Supplementary capture batches on December 4 stopped before page requests because robots.txt retrieval failed with connection refused. One independent Task 17 probe of `https://amplitude.com/docs/analytics` at `2026-12-04T06:49:19.849297+00:00` also stopped at robots.txt due to temporary DNS resolution failure. No further retry or alternate retrieval was used.

All eleven statuses remain Unknown: `user_journeys`, `session_replay`, `heatmaps`, `ab_testing`, `feature_flags`, `in_app_guidance_onboarding`, `surveys_feedback`, `apis`, `data_export`, `data_warehouse_integration` and `third_party_data_integration`. Across all 15 Amplitude capabilities the totals are 4 Full, 0 Partial, 0 None and 11 Unknown. The other four assessment entries and all four pre-existing Amplitude evidence records were preserved. No new evidence records or block references were added because no supplementary page was captured. No native/add-on/separate-product/third-party boundary is concluded from the inaccessible pages.

All four assessment JSON files parse and contain 15 unique capability IDs. Amplitude evidence IDs resolve to records mapped to the same capability; the retained December 3 extraction JSONL hash matches the records and each cited block index exists in the extraction record for its source. `python scripts/validate_evidence_record_schema.py` passed all 8 embedded examples. `python -m unittest discover -s collector/tests -v` passed all 30 tests. `git diff --check` passed.

Task 17 changed only `docs/research/assessments/amplitude.json` and this log. No PostHog files, shared schema, validator, collector, extractor, tests, README or vendor source snapshots were modified. No commit or push occurred.

## Task 18 — PostHog supplementary evidence capture and reassessment

> The complete verbatim Task 18 prompt is included below.

````
# Task 18 — PostHog supplementary evidence capture and reassessment

## Objective

Reassess all ten currently Unknown PostHog capabilities using the additional official PostHog sources identified below. Capture and extract source pages using the existing robots-aware workflow, create evidence records where warranted, and update the PostHog assessment only where the evidence supports a defensible status change.

This is an evidence and assessment task, not a redesign of the research tooling.

## Capabilities in scope

1. `user_segmentation`
2. `session_replay`
3. `heatmaps`
4. `ab_testing`
5. `feature_flags`
6. `in_app_guidance_onboarding`
7. `surveys_feedback`
8. `data_export`
9. `data_warehouse_integration`
10. `third_party_data_integration`

## Source URLs identified

Use these as the initial source list:

| Capability | Official source |
|---|---|
| User segmentation | https://posthog.com/blog/how-to-do-user-segmentation |
| Session replay | https://posthog.com/docs/session-replay |
| Session replay (product page) | https://posthog.com/session-replay |
| Heatmaps | https://posthog.com/heatmaps |
| A/B testing / experimentation | https://posthog.com/experiments |
| Feature flags | https://posthog.com/feature-flags |
| Surveys and feedback | https://posthog.com/surveys |
| Feedback collection (beta) | https://posthog.com/docs/ai-observability/collect-user-feedback |
| Data export / destinations | https://posthog.com/docs/data-pipelines/destinations |
| Data warehouse | https://posthog.com/warehouse |
| Data integrations | https://posthog.com/docs/data |

You may identify additional directly relevant official PostHog documentation pages through links within successfully captured pages, but keep the scope limited to the ten capabilities above.

## Collection requirements

1. Use the existing `vendor_page_probe.py` robots-aware collection process and `extract_vendor_page_text.py` extractor.
2. Make one supplementary collection attempt using the identified URLs.
3. Do not bypass robots.txt, change the user agent to evade restrictions, use alternate retrieval methods, or repeatedly retry failed requests.
4. If robots.txt retrieval fails, stop before requesting page bodies. Record the exact failure and leave unsupported assessments Unknown.
5. Keep raw HTML, metadata and extracted JSONL outside Git, following the existing local storage conventions.
6. Record the capture run ID, extraction run ID, source URLs, timestamps, HTTP status, hashes, block counts and extraction provenance accurately.
7. Do not use search snippets, uncaptured pages, or generated AI answers as evidence.
8. The user supplied an AI-generated answer about in-app guidance and onboarding. Treat it only as a research lead, not as an authoritative source or evidence record. Verify claims against captured official documentation.

## Assessment guidance

Apply the existing evidence schema and status definitions without modification.

- **Full:** The source establishes the capability's defined workflow.
- **Partial:** The source establishes meaningful support but also a material functional limitation or missing part of the defined workflow.
- **None:** Use only where affirmative evidence establishes absence within the defined scope.
- **Unknown:** Retain when evidence is insufficient, ambiguous, inaccessible or conflicting.

Specific interpretation checks:

### User segmentation
Determine whether PostHog supports creating and using user segments/cohorts, and distinguish reusable cohorts from simply filtering or breaking down analytics by user properties.

### Session replay
Verify the replay workflow and any material limitations. Distinguish availability of replay from plan, retention, platform or privacy restrictions.

### Heatmaps
Verify what heatmaps visualize and which platforms or interaction types they support. Apply the existing capability definition rather than assuming all heatmap functionality is equivalent.

### A/B testing
Verify the experiment workflow, variants, allocation and measurement. Distinguish experiments from feature flags alone.

### Feature flags
Verify creation and management, boolean and multivariate flags, targeting, rollout percentages, evaluation and rollback. The supplied feature-flags page content appears particularly relevant, but base the assessment on the captured source.

### In-app guidance and onboarding
The user-provided AI answer says PostHog does not ship a dedicated in-app guidance feature and does not document tooltips or product tours in the sources it consulted. It describes analytics, replay, surveys, flags and email workflows that can support onboarding indirectly.

Investigate whether official documentation establishes native product tours, walkthroughs, contextual tooltips, welcome guides or comparable in-product guidance. Do not equate onboarding analytics, email automation, surveys or feature flags with in-app guidance. Do not assign None solely from the AI answer or source silence.

### Surveys and feedback
Verify survey creation, deployment and collection of responses. Determine whether AI observability feedback collection is a separate beta workflow or relevant to the defined surveys-and-feedback capability. Record beta or product-scope limitations where supported.

### Data export
Verify outbound export and destination workflows. Do not confuse exporting data with ingesting data into PostHog.

### Data warehouse integration
Verify the direction and nature of the warehouse workflow. Determine whether PostHog can ingest from external warehouses, export to them, or both. Record supported distinctions without assuming one proves the other.

### Third-party data integration
Verify the actual integration workflows and direction of data movement. Distinguish native integrations, supported destinations/sources, APIs and third-party partner products. Do not infer comprehensive integration support from a generic integrations page.

## Evidence records and files

Expected files:

- `docs/research/vendor_sources/posthog.md`
- `docs/research/assessments/posthog.json`
- `docs/research/evidence_records/posthog.jsonl`

Update the PostHog source inventory with the newly captured sources and their relevance.

Create evidence records only for claims directly supported by captured source blocks. Follow the existing schema, IDs, provenance conventions, source-reference structure and interpretation fields. Avoid duplicating existing evidence records. Keep evidence type and assessment status distinct.

Do not modify:

- Other vendors' assessment, source or evidence files.
- The evidence schema or validator.
- Collector or extractor implementation.
- Shared tooling or tests.
- README or product website files.

## Validation

Run and report:

1. All four assessment JSON files parse and contain 15 unique capabilities each.
2. PostHog evidence records pass the existing schema and cross-field validation.
3. Every PostHog assessment evidence reference resolves to a record for the same capability.
4. All new evidence source references resolve to the correct captured extraction run, source, hash and block indexes.
5. Existing PostHog evidence and the other nine previously assessed capabilities remain unchanged unless a specific change is justified.
6. `python scripts/validate_evidence_record_schema.py` passes.
7. `python -m unittest discover -s collector/tests -v` passes.
8. `git diff --check` passes.
9. Review the final diff for unintended changes.

If collection fails, do not manufacture evidence or change statuses based on uncaptured content. Report the failure and retain Unknown where appropriate.

## Task log requirements

Append the complete Task 18 entry to `docs/development/CODEX_TASK_LOG.md`, preserving all existing entries.

Include:
- The **verbatim full text of this entire prompt**, not a summary or a reference to this conversation.
- The exact collection and extraction outcomes.
- All source URLs actually captured and their capture outcomes.
- Evidence IDs created and capability status changes, if any.
- Validation results.
- Files changed and files deliberately left unchanged.
- Explicit confirmation that no commit or push was made.

Do not create duplicate task entries. If resuming this task, update the existing Task 18 entry rather than appending another.

## Completion report

Provide:
1. A before/after status table for all ten targeted capabilities.
2. The revised totals for all 15 PostHog capabilities.
3. A concise explanation of each status change, with evidence IDs and source references.
4. Collection failures and remaining Unknowns.
5. Validation results and changed-file list.
6. Confirmation that no commit or push occurred.

Do not commit or push. Leave all changes available for manual review.
````

### Verified outcomes

**Collection:** One Task 18 collection pass used `collector/src/vendor_page_probe.py` with its normal user agent and robots check. Capture run: `run-20261204T071219.294678Z-posthog-task18`, stored under `/tmp/geo-product-source-pilot/`. The first supplied URL, `https://posthog.com/blog/how-to-do-user-segmentation`, was attempted at `2026-12-04T07:12:19.294786+00:00`. The probe stopped before a page request with exact outcome `skipped: could not retrieve robots.txt: <urlopen error [Errno -3] Temporary failure in name resolution>`. HTTP status, final URL, response bytes, HTML SHA-256 and extracted block count are not available. The other ten provided URLs were not attempted after the required stop. No extraction run was created. Capture metadata is `/tmp/geo-product-source-pilot/run-20261204T071219.294678Z-posthog-task18/01-posthog-01.json`.

**Evidence and assessment:** No new evidence records or IDs were created because no source page was captured. No capability status changed. The ten scoped capabilities remain Unknown; the other five assessment entries remain unchanged. Across all 15 PostHog capabilities: 5 Full, 0 Partial, 0 None and 10 Unknown. The supplied AI-generated guidance answer was treated only as a research lead, not evidence. Existing records and block references were preserved.

**Source inventory and files:** `docs/research/vendor_sources/posthog.md` now records the failed attempt, capture metadata location, and unattempted URLs. Task 18 changed only that source snapshot and this task log; `docs/research/assessments/posthog.json` and `docs/research/evidence_records/posthog.jsonl` were deliberately left unchanged. Other vendors' files, schema, validator, collector, extractor, tests, README and product website were not changed by Task 18.

**Validation:** All four assessment JSON files parse and contain 15 unique capability IDs. PostHog evidence IDs resolve to records mapped to the same capability, and its existing records pass schema and cross-field validation. Since there are no new evidence records, there are no new extraction references to validate. `python scripts/validate_evidence_record_schema.py` passed all 8 embedded examples; `python -m unittest discover -s collector/tests -v` passed all 30 tests; `git diff --check` passed. No commit or push occurred.

### Task 18 resumed run — complete verbatim resume prompt

~~~~
# Task 18 — Resume PostHog capability evidence assessment and reconcile GitHub task log

Resume the existing Task 18 in the GEO-to-Product Journey Analytics repository. This is a continuation after a confirmed environment-specific network failure, not a new task.

## 1. Background and network execution

The previous Task 18 attempt on 2026-12-04 failed at the first PostHog URL because DNS resolution failed inside the Codex sandbox. It stopped before requesting the page body. No extraction run was created, and all ten PostHog Unknown statuses remained unchanged.

A subsequent diagnostic established:

- DNS and HTTPS requests fail inside the Codex sandbox with `Temporary failure in name resolution`.
- The same requests succeed when approved to run outside the sandbox.
- PostHog and Amplitude documentation URLs return HTTP 200 and deliver page content outside the sandbox.
- `https://posthog.com/robots.txt` returns HTTP 200. Its body contains only a sitemap declaration and no explicit `Disallow` rules.
- The user's Fedora terminal independently confirmed successful connectivity.

**Network requirement:** Run source collection with approved unsandboxed network access. If sandbox execution fails, request the necessary network approval rather than treating the DNS failure as a source-access failure or repeatedly retrying inside the sandbox.

## 2. Objective

Capture and assess the ten PostHog capabilities that remain Unknown, using official PostHog source pages and the existing robots-aware collection and extraction tools.

The ten capabilities are:

1. `user_segmentation`
2. `session_replay`
3. `heatmaps`
4. `ab_testing`
5. `feature_flags`
6. `in_app_guidance_onboarding`
7. `surveys_feedback`
8. `data_export`
9. `data_warehouse_integration`
10. `third_party_data_integration`

## 3. Official source URLs

Attempt these 11 user-supplied official PostHog URLs:

1. https://posthog.com/blog/how-to-do-user-segmentation
2. https://posthog.com/docs/session-replay
3. https://posthog.com/session-replay
4. https://posthog.com/heatmaps
5. https://posthog.com/experiments
6. https://posthog.com/feature-flags
7. https://posthog.com/surveys
8. https://posthog.com/docs/ai-observability/collect-user-feedback
9. https://posthog.com/docs/data-pipelines/destinations
10. https://posthog.com/warehouse
11. https://posthog.com/docs/data

Use the existing collector at `collector/src/vendor_page_probe.py` and extractor at `collector/src/extract_vendor_page_text.py`. Inspect their actual CLI usage and existing configuration before running them. Do not invent command-line arguments.

The collector must perform its normal robots.txt check. Do not bypass robots.txt or use an alternative retrieval mechanism to evade restrictions.

A successful robots.txt check for the host should not cause an unrelated page failure to abort the remaining URL attempts. If the existing collector supports independent per-URL processing, use that behavior. If it does not, do not modify shared collector code as part of this task; report the limitation and capture what can safely be captured using the existing supported workflow.

Do not repeatedly retry failed URLs. Record individual failures and continue where the collector permits.

## 4. Evidence and assessment rules

- Assess all ten capabilities, not just the pages that appear most promising.
- Use captured page bodies and extracted blocks as evidence.
- User-supplied AI-generated summaries and search snippets are research leads, not evidence records.
- Do not create evidence records for claims unsupported by captured source content.
- A single sufficient official source can support a status; do not impose an unnecessary multiple-source requirement.
- Distinguish native PostHog functionality from integrations, partner products, and third-party tools.
- In-app guidance and onboarding means product tours, walkthroughs, contextual tooltips, welcome guides, and step-by-step in-product guidance. Analytics, onboarding emails, surveys, and feature flags alone do not establish this capability.
- A/B testing and feature flags must be evaluated separately.
- For data capabilities, distinguish outbound exports, warehouse functionality, and inbound third-party data integration.
- Paid-plan restrictions alone do not make a capability Partial. Record plan or product limitations separately.
- Use Full, Partial, None, or Unknown according to the existing project definitions. Never infer None from silence or failure to find documentation.
- For every retained Unknown, explain the specific evidence gap rather than merely stating that evidence was unavailable.

## 5. Files in scope for the assessment

Update only:

- `docs/research/vendor_sources/posthog.md`
- `docs/research/assessments/posthog.json`
- `docs/research/evidence_records/posthog.jsonl`
- `docs/development/CODEX_TASK_LOG.md`

Keep raw captures and extracted JSONL in the existing local-only storage location. Do not add raw HTML or extracted source data to Git.

Preserve existing evidence records and append new records. Preserve unrelated assessment entries and their existing statuses unless new captured evidence justifies a change.

## 6. Mandatory GitHub task-log reconciliation

This is required before implementation, not an optional documentation step.

### Before implementation

1. Identify the current repository, branch, and GitHub remote.
2. Fetch the latest remote branch without overwriting local work.
3. Inspect the latest committed version of `docs/development/CODEX_TASK_LOG.md` on GitHub.
4. Inspect the local version of the same file.
5. Identify:
   - The most recent task entry published on GitHub.
   - Task entries present locally but missing remotely.
   - Task entries missing from both copies, if identifiable from available task records.
   - Incomplete entries, including missing exact prompts or verified outcomes.
6. Compare task numbers and chronology. Do not assume that the highest task number means all earlier tasks are complete.
7. Reconcile missing entries using available sources, including existing local files, Git history, and available task/conversation records.

### Historical accuracy

- Preserve existing entries and original content.
- Recover exact historical prompts and outcomes where available.
- Never invent or reconstruct supposedly verbatim prompts from incomplete information.
- If an exact historical prompt or outcome cannot be recovered, explicitly mark that portion as unavailable and explain what is missing.
- Do not duplicate existing entries.
- Preserve chronological ordering.
- Do not remove or rewrite valid historical information merely to standardize formatting.

### Task 18 log update

After completing the resumed Task 18 work:

1. Preserve the original Task 18 entry and its earlier failed-attempt outcome.
2. Add the complete verbatim Task 18 resume prompt.
3. Append the verified outcomes of the resumed run chronologically.
4. Include capture and extraction run IDs, storage paths, hashes, per-URL outcomes, status changes, evidence additions, validation results, and publication details.
5. Ensure GitHub's log contains Task 18 and all recoverable missing historical updates.
6. Review the final log against local task history and GitHub history.

Do not duplicate Task 18. Update its existing entry.

## 7. Validation

After updating the files:

1. Confirm all four vendor assessment JSON files parse and contain exactly 15 unique capability entries each.
2. Validate all PostHog evidence records against the existing schema and cross-field rules.
3. Confirm every assessment evidence reference resolves to an existing PostHog evidence record.
4. Verify extraction run IDs, hashes, source URLs, block references, and provenance against actual local capture and extraction outputs.
5. Confirm existing PostHog evidence records remain intact.
6. Run the existing schema validator.
7. Run `python -m unittest discover -s collector/tests -v`.
8. Run `git diff --check`.
9. Review the final diff and confirm no unexpected files changed.
10. Ensure no raw HTML, extracted JSONL, credentials, or secrets are included in the commit.

Do not publish if validation fails or unexpected changes are present.

## 8. Commit and publish to GitHub — required

After successful validation and task-log reconciliation:

1. Review `git status` and the complete diff.
2. Confirm that the intended changes are limited to:
   - `docs/research/vendor_sources/posthog.md`
   - `docs/research/assessments/posthog.json`
   - `docs/research/evidence_records/posthog.jsonl`
   - `docs/development/CODEX_TASK_LOG.md`
3. Preserve all pre-existing user changes. Do not include unrelated changes in the commit.
4. Commit the verified changes with a descriptive message, for example:

   `Complete PostHog capability evidence assessment`

5. Push to the existing GitHub repository `gagadanalyst/geo-to-product-journey-analytics`, on the current working branch.
6. Do not create a new branch or pull request.
7. Do not force-push, rewrite history, or amend unrelated commits.
8. Verify that the remote contains the pushed commit.

If safe publication is not possible, stop and explain why rather than discarding or overwriting work.

## 9. Completion report

Report:

- All 15 final PostHog capability statuses, identifying changes from the previous assessment.
- Evidence records added and their source coverage.
- Capture and extraction run IDs, paths, hashes, and per-URL outcomes.
- Any remaining Unknown statuses and their specific evidence gaps.
- Validation results.
- GitHub task-log reconciliation: latest remote task entry before the run, missing entries recovered, and any unrecoverable historical information.
- Changed files.
- Commit hash and branch.
- GitHub repository URL and confirmation that the remote contains the commit.

Do not claim a successful capture, status reassessment, validation, commit, or push unless verified from actual outputs.
~~~~

### Verified outcomes of the resumed Task 18 run


**GitHub/local task-log reconciliation:** Repository `gagadanalyst/geo-to-product-journey-analytics`, branch `main`, remote `origin` (`https://github.com/gagadanalyst/geo-to-product-journey-analytics.git`). `git fetch origin main` completed; fetched `FETCH_HEAD` is `d134fbf7a9e877b0a89157d92d03dd31985b5bca` (merge PR #3, 2026-12-03). The committed remote tree has no `docs/development/CODEX_TASK_LOG.md`, so there is no task entry published on GitHub to identify. The local untracked log records Tasks 1–18 plus a `Task N` template placeholder. All numbered tasks 1–18 are present locally; no missing number can be identified from the available local history. Task 17's local entry contains outcomes but not its full prompt; its temporary file only pointed to the conversation. The exact historical Task 17 prompt is not being reconstructed in this resume. The current Task 18 original entry, its failed first attempt, and the full verbatim resume prompt are retained in this file. The local `main` branch is one existing commit ahead of fetched remote (`b9c00b5`, “feat: add vendor source research and evidence validation”); it is pre-existing and was not amended.

**Resumed capture:** The earlier Task 18 sandbox failure (`run-20261204T071219.294678Z-posthog-task18`) and this successful run are both retained in the source inventory. Approved unsandboxed collection used the existing `capture_page(url, run_dir)` collector function, which performs a robots.txt check for each URL. Capture run `run-20261204T073400.370693Z-posthog-task18-resume` is stored at `/home/mrae/.local/share/geo-product-source-pilot/run-20261204T073400.370693Z-posthog-task18-resume/`. Each of the eleven supplied URLs returned success/HTTP 200, with a body and HTML SHA-256:

| URL | Outcome | Captured at UTC | HTML SHA-256 | Extracted blocks |
|---|---|---|---|---:|
| https://posthog.com/blog/how-to-do-user-segmentation | HTTP 200 | 2026-12-04T07:34:00.370854+00:00 | `af88799c0190be89e9a4e6ebd68e607732fd330e890e60d0673a43c55315f7fb` | 65 |
| https://posthog.com/docs/session-replay | HTTP 200 | 2026-12-04T07:34:00.815035+00:00 | `2887acb9e316faafe7dafb1d79be308e25426235e1fe71b16eaf0844ba04f60f` | 57 |
| https://posthog.com/session-replay | HTTP 200 | 2026-12-04T07:34:01.056764+00:00 | `34277e5c7d1f70c39d83347f141e8460bc97622ef215e6411eab366ff341662f` | 165 |
| https://posthog.com/heatmaps | HTTP 200 | 2026-12-04T07:34:01.308316+00:00 | `47453daca9f30d81b43d7a3592be254070c840f9569b43bee19184e5f6d349dd` | 28 |
| https://posthog.com/experiments | HTTP 200 | 2026-12-04T07:34:01.732562+00:00 | `b0c9aa93a8a768aa904ca0f77aa878a079780db889de50c937a4bf1efc313c69` | 193 |
| https://posthog.com/feature-flags | HTTP 200 | 2026-12-04T07:34:02.268254+00:00 | `d0be25ba72b238d6ad484c3ed8e199dd9f08754adc78e0d754c91ac4e3b1728c` | 174 |
| https://posthog.com/surveys | HTTP 200 | 2026-12-04T07:34:02.526314+00:00 | `1257723bdcd7e6e83715811adba060478d70cbfb378d221602262ec29216a7fe` | 161 |
| https://posthog.com/docs/ai-observability/collect-user-feedback | HTTP 200 | 2026-12-04T07:34:02.813663+00:00 | `03bfe88d2151bc244ccab6f5294420f33664ef4935d6602ff666932c4ab25b89` | 104 |
| https://posthog.com/docs/data-pipelines/destinations | HTTP 200 | 2026-12-04T07:34:03.188347+00:00 | `10af7630a02a2133db88533ecd448aaf4dcc69d47b2b1f8113239bcf36d7d87b` | 34 |
| https://posthog.com/warehouse | HTTP 200 | 2026-12-04T07:34:03.425676+00:00 | `6b01e733cc022fe2f070eecfca45d6848702d87058d1fd2507362c707f0c75e9` | 100 |
| https://posthog.com/docs/data | HTTP 200 | 2026-12-04T07:34:03.676327+00:00 | `04ecfa49a37418b2fa84a8557d9d544ac51860cf5906c65e1e5994c23eabd6b7` | 35 |

The extractor CLI was run as `python collector/src/extract_vendor_page_text.py /home/mrae/.local/share/geo-product-source-pilot/run-20261204T073400.370693Z-posthog-task18-resume`. Extraction run `extraction-run-20261204T073414.545406Z` is at `/home/mrae/.local/share/geo-product-source-pilot/extraction-run-20261204T073414.545406Z/vendor_page_text.jsonl`; 11 pages; extraction timestamp `2026-12-04T07:34:13.601320+00:00`; JSONL SHA-256 `18feaadbe3bdec28b25252a70ecb30954265a9e6004413af61432f22c0dc3353`. Extractor version is undeclared/null. Raw bodies, capture metadata and extracted JSONL remain outside Git.

**Reassessment:**

| Capability | Previous | Final |
|---|---|---|
| `user_segmentation` | Unknown | Partial |
| `session_replay` | Unknown | Full |
| `heatmaps` | Unknown | Full |
| `ab_testing` | Unknown | Full |
| `feature_flags` | Unknown | Full |
| `in_app_guidance_onboarding` | Unknown | Unknown |
| `surveys_feedback` | Unknown | Full |
| `data_export` | Unknown | Full |
| `data_warehouse_integration` | Unknown | Unknown |
| `third_party_data_integration` | Unknown | Full |

User segmentation is Partial because the official article supports exploring segmented users with Product Analytics, but does not establish reusable cohort creation/saving/sharing (`ev-posthog-user-segmentation-tools-001`, blocks 38–39). Session Replay is Full based on recording/playback, supported web/mobile SDKs, event timelines, capture rules and masking/retention controls (`ev-posthog-session-replay-workflow-002`, session-replay docs blocks 1, 16, 18, 21, 27). Its product page separately states 5,000 recordings/month free before metered usage (`ev-posthog-session-replay-usage-001`, block 159); this usage threshold does not reduce support status. Heatmaps is Full for click, mouse movement, scroll, dead-click and rage-click maps, with documented viewer and SDK/event prerequisites (`ev-posthog-heatmaps-workflow-001`, blocks 10, 14, 16, 23, 25). A/B testing is Full: experiment types, targeting, metrics, variants and statistical engines are directly described (`ev-posthog-ab-testing-workflow-002`, blocks 10, 40, 46, 80), with Feature Flags as the experiment mechanism. Feature Flags is Full for boolean/multivariate variants, targeting, rollouts, kill switches and SDK/API evaluation (`ev-posthog-feature-flags-management-002`, blocks 10, 38, 45, 48, 54, 64, 67). The page's first-million-requests free quota and metered usage are recorded separately (`ev-posthog-feature-flags-usage-001`, block 168).

Surveys and feedback is Full for in-product/API surveys, question types, targeting, response collection and analysis (`ev-posthog-surveys-workflow-001`, blocks 10, 54, 58, 71). AI Observability's trace feedback is a distinct beta integration with Surveys (`ev-posthog-ai-feedback-surveys-beta-001`, blocks 1, 2, 7, 80); general Surveys page usage is first 1,500 responses/month free then metered (`ev-posthog-surveys-usage-001`, block 155). Data export is Full for real-time outbound event exports to preconfigured destinations or custom HTTP webhooks, with filtering and monitoring (`ev-posthog-data-export-destinations-001`, blocks 1, 6, 7, 10, 12). Third-party data integration is Full based on separately evidenced inbound named sources into PostHog Warehouse (`ev-posthog-third-party-inbound-integrations-001`, Warehouse blocks 10, 27) and outbound destination/webhook forwarding (`ev-posthog-third-party-outbound-destinations-001`, Data Pipelines blocks 6–8, 10).

In-app guidance remains Unknown: the captured pages do not establish native tours, walkthroughs, tooltips or welcome guides; no absence is inferred from silence. Data warehouse integration remains Unknown: Warehouse is PostHog's own beta database and the source page documents third-party sources flowing into it (`ev-posthog-warehouse-sync-beta-001`, blocks 10, 11, 27, 93, 95), but does not establish integration to or from external warehouses such as Snowflake or BigQuery. Across all 15 PostHog capabilities, final totals are 12 Full, 1 Partial, 0 None and 2 Unknown.

**Evidence added:** 14 records appended; the nine existing records remain in the file. New IDs: `ev-posthog-user-segmentation-tools-001`, `ev-posthog-session-replay-workflow-002`, `ev-posthog-heatmaps-workflow-001`, `ev-posthog-ab-testing-workflow-002`, `ev-posthog-feature-flags-management-002`, `ev-posthog-surveys-workflow-001`, `ev-posthog-ai-feedback-surveys-beta-001`, `ev-posthog-data-export-destinations-001`, `ev-posthog-warehouse-sync-beta-001`, `ev-posthog-third-party-inbound-integrations-001`, `ev-posthog-third-party-outbound-destinations-001`, `ev-posthog-session-replay-usage-001`, `ev-posthog-feature-flags-usage-001`, and `ev-posthog-surveys-usage-001`. All new source blocks map to the extraction artifact above.

**Validation:** All four assessment files parse and have 15 unique capabilities. All 23 PostHog evidence records pass Draft 2020-12 schema and cross-field checks. Every PostHog assessment evidence ID resolves to a record mapped to that capability. The 14 new records' source IDs/URLs, capture times, HTML hashes, extraction JSONL hash and block indexes were checked against capture/extraction artifacts; all eleven raw capture bodies exist. The nine original record objects were retained. `python scripts/validate_evidence_record_schema.py` passed all 8 examples; `python -m unittest discover -s collector/tests -v` passed all 30 tests; `git diff --check` passed. The initial custom provenance check caught missing block indexes in the new records; they were rebuilt from the extraction artifact and all checks then passed.

**Files intended for Task 18 publication:** `docs/research/vendor_sources/posthog.md`, `docs/research/assessments/posthog.json`, `docs/research/evidence_records/posthog.jsonl`, and `docs/development/CODEX_TASK_LOG.md`. Other local changes to README/vendor snapshots and other vendors' assessment/evidence artifacts predate this resumed Task 18 work and will remain unstaged. Publication details will be appended after the commit/push is verified.

### Task 18 publication verification

The validated Task 18 changes were committed on branch `main` as `9beaeb395f2b19d21036fb728d0a7bf0a66cf989` (`Complete PostHog capability evidence assessment`). The commit changes exactly the four intended files listed above. `git push origin main` succeeded as a fast-forward from remote `d134fbf7a9e877b0a89157d92d03dd31985b5bca` to `9beaeb395f2b19d21036fb728d0a7bf0a66cf989`; `git ls-remote origin refs/heads/main` independently returned that same commit for `refs/heads/main`. The push also advanced the pre-existing local source-research commit `b9c00b5` that was already ahead of the fetched remote; it was not amended or included in the Task 18 commit's file changes. No branch or pull request was created, and no force push or history rewrite occurred. Pre-existing unrelated working-tree changes remain unstaged and uncommitted.

## Task 19 — Complete Amplitude and Pendo capability evidence assessments

### Verbatim Task 19 prompt

````text
# Task 19 — Complete Amplitude and Pendo capability evidence assessments

Continue the GEO-to-Product Journey Analytics project. Assess the remaining Unknown capabilities for Amplitude and Pendo in one task, completing Amplitude before starting Pendo.

First inspect the repository and existing task history to confirm the next sequential task number. Task 18 has been completed and published; Task 19 is expected, but verify rather than assume.

## 1. Objectives

Complete the evidence-based assessment of:

**Amplitude — 11 currently Unknown capabilities**

1. `user_journeys`
2. `session_replay`
3. `heatmaps`
4. `ab_testing`
5. `feature_flags`
6. `in_app_guidance_onboarding`
7. `surveys_feedback`
8. `apis`
9. `data_export`
10. `data_warehouse_integration`
11. `third_party_data_integration`

**Pendo — 1 currently Unknown capability**

1. `feature_flags`

Do not reassess unrelated capabilities unless newly captured evidence directly contradicts an existing assessment. Preserve all existing evidence and statuses otherwise.

## 2. Research approach

Use the user-supplied official URLs below as starting points. Also perform targeted web searches to discover additional relevant official vendor documentation and product pages.

Prioritize:
- Official product documentation and support articles.
- Official product feature pages.
- Official integration documentation and directories.
- Official pricing and plan documentation where relevant to limitations.
- Official release notes or technical documentation when necessary to resolve ambiguity.

Search snippets and AI-generated summaries are discovery aids only. Do not use them as evidence records. Follow relevant links to the actual official pages and capture their content.

Do not require multiple sources where one authoritative source sufficiently establishes a capability. Equally, do not assume that a marketing page establishes every technical detail implied by a capability definition.

### Amplitude source leads

1. User journeys: https://amplitude.com/explore/product/user-journey-mapping-tools
2. Session replay:
   - https://amplitude.com/explore/analytics/session-replay-vs-heatmaps
   - https://amplitude.com/session-replay
3. Heatmaps:
   - https://amplitude.com/explore/analytics/session-replay-vs-heatmaps
   - https://amplitude.com/heatmaps
4. A/B testing: https://amplitude.com/explore/experiment/feature-flags-vs-ab-testing
5. Feature flags: https://amplitude.com/compare/best-analytics-platforms-session-replay-feature-flags
6. In-app guidance and onboarding: https://amplitude.com/explore/product/product-discoverability
7. Surveys and feedback: https://amplitude.com/explore/product/in-app-surveys
8. APIs: https://amplitude.com/integrations
9. Data export: https://amplitude.com/integrations
10. Data warehouse integration: https://amplitude.com/integrations
11. Third-party data integration: https://amplitude.com/integrations

The integrations page is a discovery lead for four separate capabilities, not sufficient evidence by itself. Find specific documentation or integration descriptions that establish what is supported and in which direction.

### Pendo source lead

Feature flags:
https://support.pendo.io/hc/en-us/articles/360043325411-Optimizely-Full-Stack-Use-Pendo-Segments-in-Feature-Flags-and-Experimentation

This page documents an Optimizely integration. Determine precisely what Pendo supplies and what Optimizely supplies. Do not classify third-party flag functionality as native Pendo feature-flag management.

Search official Pendo documentation for any separate native feature-flag capability or product. Do not infer absence from a lack of documentation.

## 3. Capability definitions and assessment rules

Use the project's existing canonical capability definitions and status definitions. Do not modify the schema or definitions.

Status meanings:

- **Full:** Directly supports the capability as defined.
- **Partial:** Supports some, but not all, of the capability or has meaningful functional limitations.
- **None:** Affirmative evidence establishes that the capability is unavailable within the defined scope.
- **Unknown:** Available evidence is insufficient, ambiguous, or conflicting.

Important distinctions:

- User journeys means analysis of paths users take through a product; do not confuse it with generic funnel analysis.
- Session replay and heatmaps are separate capabilities.
- A/B testing and feature flags are separate capabilities. A flag used for rollout does not automatically establish experimentation.
- In-app guidance and onboarding means product tours, walkthroughs, contextual tooltips, welcome guides, and step-by-step in-product guidance. Analytics, onboarding emails, surveys, and feature flags alone do not establish this capability.
- Surveys and feedback means mechanisms for collecting user opinions or feedback; distinguish native functionality from integrations.
- APIs means documented programmatic interfaces, not merely an integration directory.
- Data export means outbound movement of product data.
- Data warehouse integration means integration with external data warehouses, including supported direction and mechanisms. A vendor's own internal or proprietary warehouse is not automatically an external warehouse integration.
- Third-party data integration means inbound or bidirectional integration with external data sources. Distinguish it from outbound export.
- Distinguish native functionality, separate vendor products, add-ons, partner products, and third-party integrations.
- Paid-plan restrictions alone do not make a capability Partial. Record plan restrictions separately.
- Do not infer None from source silence.
- Explain the specific evidence gap for every remaining Unknown.

## 4. Collection and extraction

Use the existing project tools:

- `collector/src/vendor_page_probe.py`
- `collector/src/extract_vendor_page_text.py`

Inspect their actual CLI usage and current configuration before executing them. Do not invent arguments or alter their behavior without authorization.

Use approved unsandboxed network access for collection if the Codex sandbox encounters DNS failures. The previous PostHog run established that sandbox DNS resolution can fail while approved unsandboxed access succeeds.

For every URL:
1. Perform the collector's normal robots.txt check.
2. Capture the actual page body where permitted.
3. Record HTTP status and individual failures.
4. Continue with other permitted URLs when one page fails, if the existing collector supports independent per-URL processing.
5. Do not bypass robots.txt or repeatedly retry failed URLs.

Keep raw HTML and extracted JSONL in the existing local-only storage location. Do not commit raw captures or extracted source data.

Capture enough relevant official pages to resolve the 12 Unknowns. Avoid collecting unrelated pages simply to increase the number of sources.

## 5. Vendor-by-vendor execution order

### Phase A — Amplitude

Complete all 11 Amplitude Unknowns before beginning the Pendo assessment.

For each capability:
- Review the supplied URL leads.
- Search official Amplitude sources for additional relevant documentation.
- Capture and extract relevant pages.
- Evaluate the capability independently.
- Add evidence records only for claims supported by captured source content.
- Update the status only when the evidence justifies it.
- Document plan restrictions, dependencies, product boundaries, and unresolved gaps.

Update:
- `docs/research/vendor_sources/amplitude.md`
- `docs/research/assessments/amplitude.json`
- `docs/research/evidence_records/amplitude.jsonl`

Preserve the existing four Amplitude evidence records and all unrelated assessment entries.

### Phase B — Pendo

Only after Phase A is complete, investigate Pendo's remaining `feature_flags` Unknown.

Review the supplied Optimizely integration article and search official Pendo documentation for any native feature-flag capability.

Determine:
- Whether Pendo itself provides flag creation and management.
- Whether Pendo only supplies visitor segments or analytics to an external flagging platform.
- Which product controls targeting, rollout, experimentation, and flag lifecycle.
- Whether any separate native Pendo capability is documented.
- What remains Unknown if the evidence does not establish native functionality.

Update:
- `docs/research/vendor_sources/pendo.md`
- `docs/research/assessments/pendo.json`
- `docs/research/evidence_records/pendo.jsonl`

Preserve all existing Pendo evidence records and unrelated assessment entries.

## 6. Evidence record requirements

Follow `docs/research/EVIDENCE_RECORD_SCHEMA.md` and the existing vendor evidence-record conventions.

For every new record:
- Use captured source content.
- Preserve source URL, title, capture and extraction provenance.
- Include exact extraction run ID and SHA-256.
- Reference valid block indexes.
- Use the appropriate evidence type: support, limitation, dependency, or context.
- Explain the interpretation and relevant product boundary.
- Keep assessment status separate from evidence records.

Do not alter the schema, validator, extractor, collector, or tests.

Update the vendor source inventory documents with the new source pages, their capture outcomes, and their relevance to the capabilities.

## 7. Mandatory GitHub task-log reconciliation

Before implementation:

1. Identify the current repository, branch, and GitHub remote.
2. Fetch the latest remote branch without overwriting local work.
3. Inspect the latest committed `docs/development/CODEX_TASK_LOG.md` on GitHub.
4. Compare it with the local task log.
5. Identify the most recent published task, missing task entries, and incomplete entries.
6. Reconcile recoverable historical entries using local files, Git history, and available task records.
7. Preserve chronology and avoid duplicates.

Historical accuracy:
- Recover exact prompts and outcomes where available.
- Never fabricate supposedly verbatim historical prompts.
- Mark unrecoverable information explicitly as unavailable.
- Preserve existing valid task-log content.

At task completion:
- Add the complete verbatim Task 19 prompt.
- Append verified outcomes chronologically.
- Include both vendor phases, capture and extraction run IDs, paths, hashes, per-URL outcomes, status changes, evidence additions, validation results, and publication details.
- Record any historical log reconciliation and remaining gaps.
- Update the existing task entry if it already exists; do not duplicate it.

## 8. Validation

After both vendor assessments are updated:

1. Confirm all four assessment JSON files parse.
2. Confirm each vendor assessment contains exactly 15 unique capability entries.
3. Validate all Amplitude and Pendo evidence records against the existing schema and cross-field rules.
4. Confirm every assessment evidence reference resolves to an existing evidence record for the correct vendor and capability.
5. Verify all new extraction run IDs, hashes, URLs, block indexes, and provenance against actual local artifacts.
6. Confirm existing evidence records remain intact.
7. Run the existing schema validator.
8. Run `python -m unittest discover -s collector/tests -v`.
9. Run `git diff --check`.
10. Review the complete final diff and `git status`.
11. Confirm no raw HTML, extracted JSONL, credentials, secrets, or unrelated files are staged.

Do not publish if validation fails or unexpected changes are included.

## 9. Commit and publish to GitHub — required

After both vendor phases, task-log reconciliation, and all validation succeed:

1. Inspect all pre-existing local changes before staging anything.
2. Preserve pre-existing user changes. Do not discard, overwrite, or accidentally include them.
3. Stage only the intended Amplitude and Pendo research files and the task log.
4. Review the staged diff.
5. Commit with a descriptive message, for example:

   `Complete Amplitude and Pendo capability assessments`

6. Push to the existing repository `gagadanalyst/geo-to-product-journey-analytics`, on the current working branch.
7. Do not create a new branch or pull request.
8. Do not force-push, rewrite history, or amend unrelated commits.
9. Verify the remote contains the pushed commit.

If safe publication is not possible, stop and explain why. Never discard or overwrite pre-existing work to force a push.

## 10. Completion report

Report the following separately for Amplitude and Pendo:

- Previous and final status for every capability assessed.
- Final totals of Full, Partial, None, and Unknown.
- Evidence records added.
- Official sources captured and their coverage.
- Capture and extraction run IDs, paths, hashes, and per-URL outcomes.
- Remaining Unknowns and their specific evidence gaps.
- Important product boundaries, dependencies, and plan restrictions.

Also report:
- Validation results.
- GitHub task-log reconciliation and any unrecoverable historical gaps.
- Changed files.
- Commit hash and branch.
- GitHub repository URL.
- Confirmation that the remote contains the commit.

Do not claim a successful capture, status change, validation, commit, or push unless verified from actual outputs.
````

### Verified Task 19 outcomes — 2026-12-04

**Task history and remote reconciliation.** Confirmed the repository and `origin` remote as `https://github.com/gagadanalyst/geo-to-product-journey-analytics.git`, branch `main`. Before implementation, local `HEAD` was `2929c2075179b2b5a649be9024c350872f9c121f`, matching the fetched remote branch in the prior run record. The most recent published task entry was Task 18. Tasks 1–18 are present in the local task log. The log identifies Task 17's exact historical prompt as unavailable; it was not reconstructed. Task N is a template. Task 19 was not already present, so this entry is appended once.

**Amplitude Phase A.** The existing robots-aware collector captured 19 of 20 official pages with HTTP 200; `https://amplitude.com/docs/apis/analytics` returned HTTP 404 and no body. No URL was bypassed. Capture run `run-20261204T075631.696575Z-amplitude-task19` is stored under `/home/mrae/.local/share/geo-product-source-pilot/run-20261204T075631.696575Z-amplitude-task19/`. Successful capture timestamps and original HTML hashes are listed in [the Amplitude source inventory](../research/vendor_sources/amplitude.md). The successful captures were staged as source/body pairs outside Git because the extractor requires matching metadata and body files and the collector's fixed-page CLI cannot isolate a failed page. Extraction run `extraction-run-20261204T075743.559512Z` produced 19 pages at `/home/mrae/.local/share/geo-product-source-pilot/extraction-run-20261204T075743.559512Z/vendor_page_text.jsonl`, SHA-256 `2f9edbea08e8ae1ffa65ed475d1da11f50b960d8e64c0f6299da5b31391fd5ff`; extractor version is undeclared/null. A first extractor attempt failed on the 404 metadata record, and a staging filename mismatch also failed; the corrected successful-pair staging/extraction is the run cited by records. No collector or extractor code was changed.

Amplitude moved all 11 targeted capabilities from Unknown to Full: `user_journeys`, `session_replay`, `heatmaps`, `ab_testing`, `feature_flags`, `in_app_guidance_onboarding`, `surveys_feedback`, `apis`, `data_export`, `data_warehouse_integration`, and `third_party_data_integration`. Existing four assessment entries stayed Full. Final totals are 15 Full, 0 Partial, 0 None, 0 Unknown. Nineteen evidence records were appended; existing four were preserved. IDs: `ev-amplitude-user-journeys-path-001`, `ev-amplitude-session-replay-workflow-001`, `ev-amplitude-session-replay-retention-001`, `ev-amplitude-session-replay-privacy-001`, `ev-amplitude-heatmaps-types-dependency-001`, `ev-amplitude-ab-testing-experiment-001`, `ev-amplitude-feature-flags-management-001`, `ev-amplitude-feature-flags-cohort-dependency-001`, `ev-amplitude-in-app-guides-001`, `ev-amplitude-in-app-guide-targeting-001`, `ev-amplitude-surveys-analytics-001`, `ev-amplitude-analytics-api-read-001`, `ev-amplitude-cohorts-api-write-001`, `ev-amplitude-export-api-001`, `ev-amplitude-snowflake-outbound-export-001`, `ev-amplitude-snowflake-integration-001`, `ev-amplitude-snowflake-destination-001`, `ev-amplitude-segment-inbound-001`, and `ev-amplitude-destination-catalog-outbound-001`. Product boundaries are recorded for Amplitude Analytics, Amplitude Experiment, Guides and Surveys, Amplitude Data, and third-party Segment. Retention, masking limits, SDK/data dependencies, add-on/plan constraints and export limits remain in evidence; heatmap native mobile support and some entitlement details remain open questions, while capability status is Full based on the documented supported scope.

**Pendo Phase B.** Only after completing Amplitude, collected four official pages through the existing per-URL robots-aware collector. Capture run `run-20261204T080203.222881Z-pendo-task19` is stored under `/home/mrae/.local/share/geo-product-source-pilot/run-20261204T080203.222881Z-pendo-task19/`; all four returned HTTP 200. The helper returns metadata to the caller without writing JSON files, so the exact returned metadata was persisted beside each body, with byte counts and body hashes checked, before extraction. Extraction run `extraction-run-20261204T080257.167735Z` is at `/home/mrae/.local/share/geo-product-source-pilot/extraction-run-20261204T080257.167735Z/vendor_page_text.jsonl`, SHA-256 `c5d020aefd8d30a8693e294883c250497a2e9c29056cee470069c970b1f5fd65`; it contains 4 pages and the extractor version is undeclared/null. Per-page outcomes:

| URL | Outcome | HTML SHA-256 | Blocks |
|---|---|---|---:|
| `https://support.pendo.io/hc/en-us/articles/360043325411-Optimizely-Full-Stack-Use-Pendo-Segments-in-Feature-Flags-and-Experimentation` | HTTP 200 | `1ff0d9a1a8ac7ecf8810f0c48ff70f1cc3c60c688c89d1b950400727974f3034` | 25 |
| `https://support.pendo.io/hc/en-us/articles/42476316360731-Pendo-MCP-tools-for-AI-agents` | HTTP 200 | `48efaed6713805544d1ef926f3db3a0e0e9123425ca460560d55eb9b26ca4ef3` | 704 |
| `https://www.pendo.io/pendo-blog/introducing-novus/` | HTTP 200 | `ab1650a7c826c67da70190a1030fb9a9422a8b13efac398fd2bba353e59c4d64` | 66 |
| `https://www.pendo.io/integrations/optimizely/` | HTTP 200 | `52caaecb14ebb53269f353eb1efae928cb7b20831db8f904a395855963700467` | 17 |

Pendo `feature_flags` changed from Unknown to Partial. The first-party Novus article describes setting up a flag with compound rollout segments, but does not establish flag runtime evaluation, SDK/API delivery, disablement or rollback. The MCP page mentions feature-flag tools for segments but does not define their operations, so it is ambiguous context. In the separate Optimizely integration, Pendo provides visitor segment/report data and Optimizely evaluates experiments and controls flag rollout. Two records were appended: `ev-pendo-novus-flag-rollout-001` and `ev-pendo-mcp-flag-tools-context-001`. Existing 30 records were preserved. Pendo totals across all 15 capabilities are 12 Full, 3 Partial, 0 None and 0 Unknown (the other two Partial statuses predate Task 19).

**Validation.** All four assessment JSON files parse and contain 15 unique capabilities. The schema validator passed; all 30 collector tests passed; `git diff --check` passed. A custom validation applied the schema and cross-field checks to all 23 Amplitude and 32 Pendo records; all assessment evidence references resolved to the same capability; extraction run IDs, JSONL hashes, source IDs/URLs, capture timestamps, original HTML hashes and block ranges matched local extraction artifacts. The custom check first caught `open_questions` values entered as strings in the two new Pendo records; they were corrected to arrays, and the complete check then passed. The 4 Amplitude and 30 Pendo pre-existing evidence records remain in their JSONL files. Only the eleven targeted Amplitude entries and the single targeted Pendo entry were changed.

**Files changed by Task 19:** `docs/research/vendor_sources/amplitude.md`, `docs/research/assessments/amplitude.json`, `docs/research/evidence_records/amplitude.jsonl`, `docs/research/vendor_sources/pendo.md`, `docs/research/assessments/pendo.json`, `docs/research/evidence_records/pendo.jsonl`, and `docs/development/CODEX_TASK_LOG.md`. Pre-existing changes to the vendor README, Mixpanel source inventory/artifacts, shared research workflow and other untracked assessment/evidence files were preserved and were not included. The earlier 2026-12-03 discovery sections in the Amplitude and Pendo source snapshots also remain unstaged; only their Task 19 supplementary sections are staged. Raw captures and extraction JSONL remain local and are not staged.

**Publication:** The seven-file Task 19 assessment change was committed on `main` as `b5a207a3933357a19c768d5b508b0132c6192eec` (`Complete Amplitude and Pendo capability assessments`). `git push origin main` advanced GitHub from `2929c2075179b2b5a649be9024c350872f9c121f` to that commit. A subsequent `git ls-remote origin refs/heads/main` returned `b5a207a3933357a19c768d5b508b0132c6192eec`, verifying publication. This log publication record is being added in a follow-up documentation commit. No branch, pull request, force push, history rewrite, or amendment was used. Raw capture/extraction files were not included. Earlier discovery additions in the Amplitude and Pendo snapshots and unrelated existing README, Mixpanel, and workflow changes remain unstaged and uncommitted.

## Task 20 — Introduce inbound/outbound integration assessments

### Verbatim Task 20 prompt

````text
# Task 20 — Introduce inbound/outbound integration assessments

## Objective

Introduce a consistent inbound/outbound assessment dimension for integration capabilities across PostHog, Amplitude, Mixpanel, and Pendo.

The project currently has 15 capabilities. Preserve that catalogue.

This task prioritizes the assessment structure, consistency, and methodology. It is not a comprehensive vendor research or evidence-collection exercise.

## Important execution constraints

Only approximately 15% of the monthly Codex usage allowance remains.

Work economically:
- Inspect only files necessary for this task.
- Prefer existing evidence and source inventories.
- Do not repeat research or recapture already captured pages.
- Do not run broad web searches.
- Do not refactor unrelated code.
- Avoid adding dependencies.
- Keep changes small and reviewable.
- Do not spend time resolving every Unknown status.

If the task cannot be completed safely within a focused implementation, finish the essential data-model and methodology work, document what remains, and stop.

## Baseline and repository safety

Before editing:

1. Verify Task 19's published baseline. Its final remote commit was `3568244f4ad6a3413c722975d459a83577645297` on `main`.
2. Inspect the current branch, working tree, and remote state.
3. Inspect the relevant assessment, evidence schema, methodology, and comparison UI files.
4. Preserve existing local changes.

Known pre-existing local changes include discovery edits in Amplitude and Pendo source snapshots and unrelated README, Mixpanel, and workflow changes. These must not be discarded, overwritten, or included in this task's commit.

Verify the next task number in `docs/development/CODEX_TASK_LOG.md`.

If the working tree or remote state prevents safe implementation or publication, stop and report the issue.

## Capabilities in scope

Apply directionality to these four existing capabilities for all four vendors:

1. `apis`
2. `data_export`
3. `data_warehouse_integration`
4. `third_party_data_integration`

### Direction definitions

**Inbound:** Data flows from an external system into the assessed product.

Examples:
- External event or customer data sent through an API.
- Data imported from an external warehouse.
- Third-party data supplied to the product.

**Outbound:** Data flows from the assessed product to an external system.

Examples:
- Product data exposed through an API.
- Analytics data exported to an external warehouse.
- Product data delivered to third-party services.

### Applicability

Not every direction applies to every capability.

`data_export` is outbound-only in this comparison. Represent inbound as Not Applicable, not None or Unknown.

For the other three capabilities, assess both directions where meaningful.

## Assessment model

Use the existing statuses:

- Full
- Partial
- None
- Unknown

Each applicable direction receives its own status and evidence references.

Keep the existing overall capability status for compatibility with the current comparison.

Add a documented, consistent rule for deriving or retaining the overall status. At minimum:

- One applicable direction: overall status follows that direction.
- Both directions Full: overall status can be Full.
- A meaningful limitation in either direction must remain visible.
- Unknown evidence must not be silently treated as None or Full.
- Not Applicable must not count as a failure.

Do not change existing overall assessments merely because directional evidence is missing.

If a directional status cannot be established from existing evidence, use Unknown and document the gap.

Keep plan requirements, beta labels, third-party dependencies, and separate products distinguishable from the support status.

Do not infer inbound support from outbound evidence or vice versa.

## Implementation

### 1. Evidence and assessment structure

Inspect the existing schema and four vendor assessment files.

Make the smallest maintainable change that supports:
- Directional applicability.
- Directional status.
- Direction-specific evidence references.
- Brief directional notes or limitations.
- Existing overall status.

Preserve all 15 capabilities for each vendor.

Avoid duplicating evidence records. Reuse existing references when their content genuinely supports the relevant direction.

Do not weaken existing validation rules.

### 2. Reassess the existing evidence

Apply the directional model to all four vendors.

Use existing captured evidence first. Do not assume a capability previously marked Full is Full in both directions.

For each direction:
- Assign a status only when the evidence supports it.
- Use Unknown when evidence does not establish the direction.
- Record concise reasons for Unknown.
- Preserve existing evidence provenance.

Do not undertake broad new source collection.

### 3. PostHog source leads

Include these official pages in the PostHog source inventory or relevant assessment notes if they are not already recorded:

- https://posthog.com/docs/data-warehouse/warehouse
- https://posthog.com/docs/data-pipelines/destinations/elt-destinations

Use existing captures if available. Do not recapture them solely for this task.

Distinguish PostHog's internal Data Warehouse from inbound or outbound integration with external warehouses.

The beta label should be recorded as context or a dependency, not automatically treated as Partial.

### 4. Methodology and UI

Update the methodology to explain inbound, outbound, applicability, and directional statuses.

Inspect the existing comparison page.

If a compact directional disclosure can be implemented without significant restructuring, show inbound/outbound status details when users expand one of the four integration capabilities.

Do not redesign the site, add pages, or change the 15-capability catalogue.

If the UI change would consume disproportionate effort, complete the assessment model and methodology and report the UI work as deferred.

## Explicitly out of scope

- Comprehensive new vendor research.
- Broad recapture of vendor documentation.
- Resolving every Unknown directional status.
- Reassessing unrelated capabilities.
- Changing the existing capability taxonomy.
- Weighted scoring or vendor rankings.
- New infrastructure or dependencies.
- Collector or extractor redesign.
- Unrelated README or workflow changes.

## Validation

Run the smallest relevant validation set:

1. All four assessment files parse.
2. Each vendor retains exactly 15 unique capabilities.
3. Every directional status is valid.
4. Not Applicable is represented consistently.
5. Directional evidence references resolve to the correct vendor and capability.
6. Existing evidence records remain valid.
7. Run `python scripts/validate_evidence_record_schema.py`.
8. Run `python -m unittest discover -s collector/tests -v` only if the schema or shared validation code changes.
9. Run the relevant website build if the UI changes.
10. Run `git diff --check`.
11. Review the complete diff and verify unrelated changes are preserved.

Do not weaken tests to make validation pass.

## Task log

Append the complete verbatim task prompt and verified outcomes to `docs/development/CODEX_TASK_LOG.md`.

Preserve chronology and existing entries. Update an existing entry if resuming rather than duplicating it.

Follow the established task-log concurrency and reconciliation rules.

If the exact prompt cannot be recovered during a resume, document that limitation rather than reconstructing it.

## Git and publication

After implementation and validation:

1. Inspect the full working-tree status and diff.
2. Stage only files intentionally changed for Task 20.
3. Exclude all known pre-existing changes.
4. Commit and push to the existing repository and current branch if safe.
5. Do not force-push, create a branch, or open a PR.
6. Verify the published remote commit.

If safe publication is not possible, leave all changes intact and explain why.

## Final report

Report:
- Assessment structure implemented.
- Directional statuses for the four capabilities across all vendors.
- Remaining Unknown directions.
- Methodology and UI changes.
- Validation results.
- Files changed.
- Task-log update.
- Commit hash and remote verification if published.

Clearly distinguish verified directional support from unresolved evidence gaps.
````

### Verified Task 20 outcomes — 2026-12-04

**Baseline and repository reconciliation:** Confirmed repository `gagadanalyst/geo-to-product-journey-analytics`, branch `main`, and `origin` remote. At task start the local `HEAD` was `3568244f4ad6a3413c722975d459a83577645297`; `git ls-remote origin refs/heads/main` returned the same commit. Task 19 is the latest task-log entry; Task 20 is the next sequential task and was not already present. The Task N heading is a template. Existing uncommitted README, Mixpanel, Amplitude/Pendo source-snapshot, and research-workflow changes were inspected and preserved. No Task 20 source collection or capture was run.

**Assessment structure:** Added `directional_assessments.inbound` and `.outbound` to the four scoped capabilities in each of the four assessment files. Each direction has `applicability`, `status`, `evidence_record_ids`, and a concise `note`. Overall capability status fields and the 15-capability catalogue were preserved. `data_export.inbound` is consistently `applicability: not_applicable`, `status: Not Applicable`, and has no evidence IDs.

**Directional status matrix (Inbound / Outbound):**

| Vendor | `apis` | `data_export` | `data_warehouse_integration` | `third_party_data_integration` |
|---|---|---|---|---|
| PostHog | Unknown / Full | Not Applicable / Full | Unknown / Unknown | Full / Full |
| Amplitude | Full / Full | Not Applicable / Full | Full / Full | Full / Full |
| Mixpanel | Full / Full | Not Applicable / Full | Full / Unknown | Full / Unknown |
| Pendo | Full / Unknown | Not Applicable / Full | Unknown / Full | Full / Full |

Unknowns represent direction-specific gaps in the existing captured records. PostHog's API evidence supports analytics queries out but not external event/customer data ingestion. Its captured Warehouse is PostHog's own beta database, with external sources syncing into it; that does not establish import from or export to an external warehouse. Mixpanel documents warehouse import and separately documents Data Pipelines to cloud storage, but no outbound warehouse destination; its named partner examples establish inbound third-party flows, not outbound partner delivery. Pendo documents Track Events flowing into Pendo, but its general API/webhook material does not establish outbound API data exposure. Data Sync exports bulk event data to cloud storage for subsequent loading into a data lake, warehouse, or BI tool; this does not establish a direct warehouse destination integration or external warehouse data import. Pendo's plan/add-on conditions and PostHog Warehouse beta access remain context and do not reduce support statuses by themselves. Existing overall statuses were not changed merely because a direction remains Unknown.

**Post-task manual evidence review and correction — 2026-12-04:** Review of the captured Pendo integration overview confirmed inbound Data Source integrations, outbound Data Destination integrations, and explicit bidirectional Salesforce synchronization (referenced extracted blocks 3, 7–9, and 13). Pendo's Data Sync documentation confirms bulk event export to cloud storage for subsequent loading into a warehouse or BI tool (referenced extracted blocks 12 and 125), but does not establish a direct warehouse destination. Accordingly, Pendo `data_warehouse_integration` outbound was corrected from Full to Unknown; its inbound Unknown and overall Full statuses were preserved. Pendo `third_party_data_integration` remains Full / Full. Amplitude `apis` remains Full / Full after confirming that the Behavioral Cohorts API documents both read and write cohort operations and the Dashboard REST API returns analytics graph data. No evidence records were added or modified. The correction changes only `docs/research/assessments/pendo.json` and this task-log entry. **Evidence:** No evidence records or source captures were added or modified. Directional references reuse existing evidence records mapped to the same vendor/capability. Four assessment files, each with 15 unique capabilities, are retained. The PostHog source inventory now lists the supplied URLs `https://posthog.com/docs/data-warehouse/warehouse` and `https://posthog.com/docs/data-pipelines/destinations/elt-destinations` as uncaptured research leads; they are not cited as evidence and were not recaptured.

Manual review of the captured Pendo integrations overview confirmed that block [8] explicitly defines Data Destination integrations as outbound and gives an external data warehouse as an example. A separate capability-specific evidence record, `ev-pendo-data-warehouse-destination-001`, was added using that captured source block. Pendo `data_warehouse_integration` outbound is therefore Full; inbound remains Unknown and the overall capability remains Full. The separate Data Sync evidence describes bulk export to cloud storage for downstream loading and is not, by itself, evidence of a direct warehouse destination. Pendo `third_party_data_integration` remains Full / Full, supported by its own capability-mapped evidence. Amplitude `apis` remains Full / Full based on documented read and write API operations.

**Validation:** All four assessment JSON files parse and contain exactly 15 unique capability entries. A focused custom check validated allowed direction statuses, consistent `data_export` inbound Not Applicable representation, and all directional evidence IDs against the corresponding vendor and capability. The existing evidence-record files pass the project schema and cross-field checks; their records were not modified. `python scripts/validate_evidence_record_schema.py` passed. `git diff --check` passed. Collector tests and a website build were not run because neither shared validation code nor UI code changed.

**Task 20 files changed:** `docs/research/assessments/{posthog,amplitude,mixpanel,pendo}.json`, `docs/research/INTEGRATION_DIRECTIONAL_ASSESSMENT_METHOD.md`, `docs/research/vendor_sources/posthog.md`, and this task log. The pre-existing README, Mixpanel evidence/source snapshot, Amplitude/Pendo source snapshots, and untracked `RESEARCH_AND_ASSESSMENT_WORKFLOW.md` were not modified by Task 20.

**Publication:** Not attempted. `docs/research/assessments/mixpanel.json` was already untracked before Task 20 and contains the existing 15-capability Mixpanel assessment. Task 20 adds the required directional dimension to that file, but staging it would also publish the full pre-existing untracked assessment content, which the task explicitly requires excluding. Publishing only the other vendors would leave the four-vendor directional assessment incomplete. All Task 20 changes remain unstaged and intact pending a safe publication baseline or user direction.

## Task 21 — Resolve remaining Mixpanel evidence gaps

**Date:** 2026-12-04<br>
**Prompt source:** Current Codex conversation; exact prompt retained below.
**Status:** Completed as a targeted evidence review. The robots-aware collector could not retrieve `docs.mixpanel.com` robots.txt on the first new attempt, so collection stopped and affected unknowns remain unresolved.

### Exact prompt (verbatim)

````text
# Task 21 — Resolve remaining Mixpanel evidence gaps

## Objective

Investigate five remaining Mixpanel assessment gaps using the supplied official documentation leads and existing captured evidence.

Three overall capability Unknowns:
1. feature_flags
2. in_app_guidance_onboarding
3. surveys_feedback

Two directional Unknowns:
4. data_warehouse_integration outbound
5. third_party_data_integration outbound

This is a targeted evidence task, not a full vendor reassessment.

## Sources supplied

1. Surveys and feedback:
   https://mixpanel.com/partners/integrations/partner/survicate

2. Onboarding:
   https://docs.mixpanel.com/guides/strategic-playbooks/onboarding-playbook

3. Feature flags:
   https://docs.mixpanel.com/docs/featureflags

4. Data integrations:
   https://docs.mixpanel.com/docs/data-pipelines/integrations

## Budget constraint

Approximately 9% of the monthly Codex allowance remains.

- Inspect existing evidence first.
- Do not repeat completed research.
- Limit new capture attempts to the four supplied URLs.
- Do not conduct broad searches or explore unrelated vendor pages.
- Do not redesign the schema, validator, or UI.
- Stop if the existing capture mechanism encounters the same blocking problem.
- Do not introduce an alternate retrieval mechanism, bypass robots.txt, or repeatedly retry blocked pages.

## Repository safety

Inspect the current branch and working tree before editing.

Preserve all existing local and untracked changes. In particular, the Mixpanel assessment was previously untracked and contains existing assessment content. Do not overwrite or discard it.

Do not stage unrelated changes.

Verify the current Task 20 local state and task-log sequence before beginning.

## Assessment questions

### 1. Feature flags

Determine whether Mixpanel provides native feature-flag management.

Look for evidence of:
- Creating and managing flags.
- Targeting users or cohorts.
- Percentage or gradual rollout.
- Enabling and disabling flags.
- Runtime evaluation or SDK support.
- Rollback or release controls, if documented.

Distinguish actual flag functionality from analytics-based targeting or third-party integrations.

Reassess `feature_flags` only if the evidence supports a defensible status.

### 2. In-app guidance and onboarding

Determine whether the onboarding playbook describes:
- Analysing onboarding funnels and user behaviour; or
- Delivering onboarding experiences within a user's product.

Only the latter supports the defined capability, which includes tours, walkthroughs, tooltips, welcome guides, and step-by-step contextual guidance.

Do not classify analytics or onboarding strategy advice as in-app guidance functionality.

Do not count third-party products as native Mixpanel functionality.

### 3. Surveys and feedback

Inspect the Survicate partner listing.

Determine whether it establishes:
- Native Mixpanel survey creation; or
- A third-party Survicate integration that sends survey responses into Mixpanel.

Keep native functionality and third-party dependency distinct.

Do not change the overall capability status to Full based solely on a partner integration.

### 4. Outbound data warehouse integration

Inspect Data Pipelines documentation for explicit destinations that are external data warehouses.

Distinguish:
- External warehouse destinations.
- Cloud storage destinations.
- Internal Mixpanel storage.
- Third-party ETL services that may subsequently load data into a warehouse.

Only establish outbound warehouse support when the documented flow actually delivers Mixpanel data to an external warehouse.

### 5. Outbound third-party data integration

Inspect Data Pipelines documentation for explicit outbound integrations to external services.

Distinguish outbound data delivery from inbound sources.

Do not infer outbound support merely because an integration exists or because Mixpanel receives data from a partner.

## Evidence and assessment changes

Use the existing evidence schema and record conventions.

- Preserve existing evidence.
- Add only necessary evidence records.
- Preserve source provenance and extraction references.
- Do not use search snippets as evidence.
- Do not change unrelated capability assessments.
- Do not change the directional assessment methodology.
- Preserve existing overall statuses unless newly captured evidence justifies reassessment.

If a source cannot be captured under the existing robots-aware process, document the failure and leave the corresponding assessment Unknown.

## Validation

Run:
- Mixpanel assessment JSON parsing.
- Exactly 15 unique capabilities.
- Evidence schema and cross-field validation.
- Evidence-reference resolution.
- Existing schema validator.
- `git diff --check`.

Run collector tests only if shared collector or validation code changes, which should not be necessary.

## Task log

Append the exact prompt and verified outcomes to `docs/development/CODEX_TASK_LOG.md`, preserving previous entries and chronology.

## Publication

Do not commit or push automatically.

The Mixpanel assessment's previous untracked state must be resolved before publication. Do not stage the entire file without reviewing its complete contents and provenance.

Report the working-tree state and leave changes intact for manual review if safe publication cannot be established.

## Final report

For each of the five gaps, report:
- Existing status.
- Evidence found.
- Whether the evidence is native, third-party, inbound, or outbound.
- Recommended status.
- Remaining uncertainty.

Also report capture failures, validation results, changed files, and task-log completion.
````

### Verified outcomes

**Starting state and safety:** At start, branch was `main`. Task 20 was the latest numbered entry and Task 21 had no existing entry. The Mixpanel assessment and evidence JSONL were already untracked; the assessment contained all existing 15 capabilities and directional fields. No files were staged. Other pre-existing changes shown by `git status --short` were preserved. Assessment SHA-256 before this task: `625c1f6e3a1043d8e026a1afdf2e72630b8ed4742eb2b08061593c49c8fe16ad`. Evidence JSONL SHA-256 before this task: `264540f15dabb39a872642daa49e51ef87ddc7acea9404c34c44dd11df8d4d80`.

**Existing evidence review:** The supplied Survicate final URL already matches the final URL of the captured official Mixpanel partner listing; it was not recaptured. Existing `ev-mixpanel-survicate-survey-partner-001` describes Survicate as the survey platform and its integration as sending responses to Mixpanel. `ev-mixpanel-survicate-data-flow-001` maps that same data flow to inbound third-party integration. Existing feature-flag records cite the pricing page's Feature Flags label, active-flag limits and cohort-targeting plan entitlements, but no operational flag creation, rollout or runtime evaluation details. Existing UserGuiding and Product Fruits records establish separate third-party onboarding products and inbound interaction data, not native Mixpanel guidance. Existing warehouse evidence describes inbound warehouse connectors and a separate Data Pipelines add-on; the captured plan material does not establish external warehouse destinations. Existing directional assessments correctly leave outbound warehouse integration and outbound third-party integration Unknown.

**Collection:** One new page was attempted: `https://docs.mixpanel.com/guides/strategic-playbooks/onboarding-playbook`. The existing robots-aware probe could not retrieve `docs.mixpanel.com/robots.txt` (DNS resolution failure) before making a page request. Collection stopped immediately; the feature-flags and Data Pipelines URLs were not attempted. The Survicate source was already captured, so it was not retried. Capture metadata is at `/tmp/geo-product-source-pilot/run-20261204T084032.795747Z/`; zero pages were captured and no extraction was run. No alternate retrieval was used.

**Five gap findings and recommended statuses:**

| Gap | Existing status | Evidence and direction | Recommended status | Remaining uncertainty |
|---|---|---|---|---|
| `feature_flags` overall | Unknown | Native Mixpanel pricing lists Feature Flags, active-flag limits and cohort targeting; evidence does not document flag operations. | Retain Unknown | Creation/editing, percentage rollout, runtime SDK/evaluation, disable/rollback and release controls remain undocumented in captured evidence. |
| `in_app_guidance_onboarding` overall | Unknown | UserGuiding and Product Fruits are separate third-party onboarding products; existing records describe their interaction data flowing into Mixpanel. | Retain Unknown | Native Mixpanel tours, walkthroughs, tooltips or guides are not established; onboarding playbook could not be captured. |
| `surveys_feedback` overall | Unknown | Survicate is a separate survey platform; the existing partner listing says survey responses flow into Mixpanel as events/properties (inbound third-party integration). | Retain Unknown | Native Mixpanel survey authoring and delivery remain unestablished. The partner integration does not make Mixpanel’s overall surveys capability Full. |
| `data_warehouse_integration` outbound | Unknown (overall capability Full) | Existing evidence establishes warehouse connectors inbound to Mixpanel and separately lists Data Pipelines/cloud-storage export; no external warehouse destination is cited. | Retain outbound Unknown | Whether Data Pipelines directly delivers to an external warehouse, which warehouses, and any ETL/add-on dependency remains unknown. |
| `third_party_data_integration` outbound | Unknown (overall capability Full) | Existing named partner evidence establishes inbound flows from UserGuiding, Sprig and Survicate; it does not establish Mixpanel-to-service outbound delivery. | Retain outbound Unknown | Outbound destinations and integration direction remain undocumented in captured evidence. |

No overall or directional assessment was changed, and no evidence record was added: existing captured evidence already supports the Survicate finding, while the other official pages were inaccessible or not attempted after the robots failure.

**Validation:** Mixpanel assessment JSON parsed and contains exactly 15 unique capabilities. All Mixpanel evidence records passed the existing schema and cross-field checks; overall and directional evidence IDs resolve to records mapped to the same capability. The existing schema validator passed all 8 embedded examples. `git diff --check` passed. Collector tests were not run because no shared collector or validation code changed. No dependencies were unavailable.

**Files changed by Task 21:** This task log only. The Mixpanel assessment and evidence JSONL hashes remained unchanged; no assessment, evidence, schema, validator, collector, extractor or test file was modified. No other vendor file was changed by this task.

**Working tree and publication:** Existing modifications and untracked files remain intact and unstaged. The Mixpanel assessment remains untracked with its prior assessment content; safe publication cannot be established from the current local state. No file was staged, and no commit or push occurred.
