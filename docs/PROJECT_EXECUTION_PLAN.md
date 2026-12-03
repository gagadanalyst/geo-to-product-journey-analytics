# Project Execution Plan

## Delivery target

Build the initial **GEO-to-Product Journey Analytics** MVP within a **30-hour cap**. Prioritize a working, measurable experiment over visual polish, broad provider coverage or infrastructure complexity.

## Locked technology choices

| Area | Choice |
|---|---|
| Website | Astro + JavaScript |
| Hosting | GitHub Pages |
| Source control | Git + GitHub |
| Coding workflow | Codex CLI for bounded tasks, with manual review |
| Product analytics | Google Analytics 4 (GA4) |
| GEO collection | Gemini API |
| Collector and processing | Python |
| Raw observations | JSONL in collected_geo_data/raw/ |
| Analytical storage | DuckDB in collected_geo_data/processed/ |
| Analytics transformations | dbt Core + dbt-duckdb |
| Quality checks | pytest, Ruff and dbt tests |

BigQuery is deferred. No separate dashboard is planned for the MVP.

## Work plan and time budget

| Phase | Work | Hours |
|---|---|---:|
| 1 | Planning, repository setup and data contracts | 1.5 |
| 2 | Astro website and comparison interactions | 6.0 |
| 3 | GitHub Pages deployment and verification | 1.5 |
| 4 | GA4 setup, event instrumentation and verification | 3.5 |
| 5 | GEO prompt library and collection protocol | 2.0 |
| 6 | Gemini API runner, response capture and failure handling | 5.0 |
| 7 | JSONL processing, DuckDB loading and dbt analytical models/tests | 4.0 |
| 8 | End-to-end QA, findings and documentation | 3.0 |
|  | Contingency | 3.5 |
| **Total** |  | **30.0** |

Hours are estimates and should be tracked against actual effort. Contingency absorbs integration issues and API limitations; it is not an invitation to expand scope.

## Delivery sequence

### 1. Planning and repository setup
- Confirm the MVP requirements and repository structure.
- Define the website's platform data and capability vocabulary.
- Define the GEO observation fields and raw-record format.
- Create a minimal local development and test workflow.

### 2. Product website
- Build a responsive static Astro site under product/.
- Present profiles for PostHog, Amplitude, Mixpanel and Pendo.
- Support capability selection and platform comparison.
- Show a recommendation based on the selected requirements.
- Allow a visitor to save a shortlist during the current visit.
- Link to relevant vendor resources.
- Do not add accounts, authentication, a custom backend or a server-side database.

### 3. Deployment
- Publish through GitHub Pages.
- Verify the deployed site, navigation, comparison interactions and resource links.
- Confirm the production analytics configuration can be added safely.

### 4. Product analytics
- Configure GA4 and instrument the agreed event journey:
  `assessment_started`, `requirement_selected`, `platform_compared`, `recommendation_viewed`, `shortlist_saved` and `resource_clicked`.
- Add only useful contextual event parameters.
- Test events with real interactions and GA4 debugging/reporting tools.
- Use GA4 acquisition reports and Explorations for basic funnel and engagement analysis.

### 5. GEO prompt protocol
- Create approximately 10–12 fixed prompts across general discovery, use cases, comparisons and evaluation.
- Include prompts that do not name the four platforms to observe spontaneous mentions.
- Record prompt IDs and category, and document consistent collection conditions.
- Keep the prompt set stable for repeatable comparisons.

### 6. Gemini collection
- Call the Gemini API using an environment-supplied API key.
- Capture the prompt, provider/model, run timestamp, full response, cited URLs, detected platform mentions, status and available API metadata.
- Append raw observations to JSONL under collected_geo_data/raw/ rather than overwriting previous runs.
- Handle API errors, incomplete responses and rate limits explicitly.

### 7. Data processing and analytics engineering
- Parse raw JSONL into structured records using Python in data_pipeline/.
- Load processed observations into DuckDB under collected_geo_data/processed/.
- Retain provenance back to raw records.
- Use dbt staging, intermediate and mart models for reusable analytical transformations.
- Add a small number of meaningful dbt tests for keys, required fields and relationships.
- Produce models for platform visibility, citation frequency and visibility by prompt category/run.
- Keep GEO observations separate from GA4 reporting.

### 8. QA and reporting
- Test website interactions, event firing, collection and processing.
- Check that raw responses remain preserved and processed records are queryable.
- Produce concise findings and recommendations with sample sizes and limitations.
- Document setup, execution, analysis and known issues.

## Working method

Use one bounded task at a time:

1. Define the task and its acceptance criteria.
2. Implement with Codex CLI where useful.
3. Inspect the code and Git diff manually.
4. Run relevant tests and local checks.
5. Commit a working change.
6. Deploy and verify when the task affects the public site.
7. Update documentation and record actual hours.

Keep changes small and understandable. Avoid speculative abstractions, unnecessary dependencies and broad rewrites. Never commit API keys or other secrets.

## Assumptions and constraints

- Solo portfolio project with a strict 30-hour initial effort cap.
- Prefer free or existing service tiers; current API quotas and terms must be checked when implementation begins.
- Static website hosting; no custom application backend, login, accounts or database server.
- One GEO provider and a fixed prompt set for the first iteration.
- Public product information and non-sensitive prompts only.
- GA4 is sufficient for initial website analytics. BigQuery can be reconsidered only if raw event-level SQL, joins with GEO observations or reproducible external analysis becomes necessary.
- No standalone dashboard in the MVP; use dbt models/SQL and concise findings.

## Main risks and responses

| Risk | Response |
|---|---|
| Gemini quota, rate limits or model changes | Record model/status metadata, handle failures and document collection coverage. |
| AI responses vary between runs | Keep prompts and collection conditions stable; retain timestamped raw responses. |
| Low website traffic | Treat GA4 results as an early sample; do not overstate funnel conclusions. |
| GEO mentions mistaken for actual visibility or clicks | Label prompt observations accurately and keep them separate from visitor analytics. |
| Attribution is incomplete | Report only identifiable referral evidence; avoid causal claims. |
| Scope expands beyond available time | Enforce the 30-hour cap and defer nonessential features. |

## Definition of done

- [ ] The comparison site is deployed and its core interactions work.
- [ ] The six agreed GA4 events are verified.
- [ ] The fixed prompt set can be run through the Gemini API.
- [ ] Raw responses and metadata are preserved in JSONL.
- [ ] Processed GEO records are queryable in DuckDB.
- [ ] dbt models and tests reproduce the agreed visibility and citation measures.
- [ ] Basic GA4 acquisition and engagement analysis is documented.
- [ ] Tests, setup instructions, limitations and findings are recorded.
- [ ] Actual effort is tracked against the 30-hour cap.

**Completion means a working, reproducible measurement MVP—not proof that GEO optimization improves rankings, traffic or conversions.**
