# ProductBench — Project Specification

## 1. Purpose

Build ProductBench, a static product analytics platform comparison website, alongside a small measurement pipeline to study:

1. What selected generative AI prompts return about four product analytics platforms.
2. How visitors discover and interact with the comparison website.
3. Whether any identifiable AI-referred website traffic can be observed.

GEO observations and website analytics are separate evidence sources. The implementation must not imply that an AI mention or citation represents an actual impression, click or conversion.

## 2. Website requirements

### Platforms

The initial comparison covers:
- PostHog
- Amplitude
- Mixpanel
- Pendo

Platform descriptions and capability claims should be based on verifiable, current product information and should avoid unsupported superiority claims.

### Visitor journey and functionality

ProductBench must:
- Be responsive and built as a static Astro + JavaScript website.
- Present concise platform profiles and comparison information.
- Let visitors select required capabilities (for example, event analytics, funnels, retention, experimentation and session replay).
- Filter or compare platforms against selected requirements.
- Display a recommendation derived from the visitor's selections, with understandable criteria.
- Let visitors save a shortlist during the current visit.
- Provide links to relevant vendor resources.

Shortlist state is visit-level only. No account, login, user profile, custom backend or server-side persistence is required.

## 3. Product analytics requirements

Use Google Analytics 4 (GA4) to measure acquisition and key interactions on ProductBench.

### Required events

| Event | When it fires |
|---|---|
| `assessment_started` | Visitor begins the capability assessment/comparison journey. |
| `requirement_selected` | Visitor selects or changes a required capability. |
| `platform_compared` | Visitor initiates or views a platform comparison. |
| `recommendation_viewed` | A recommendation is displayed to the visitor. |
| `shortlist_saved` | Visitor saves a platform or shortlist. |
| `resource_clicked` | Visitor clicks a vendor/resource link. |

Use contextual parameters where they improve analysis, such as capability identifier, platform identifier, comparison count or resource type. Keep parameter names consistent and avoid sending personally identifying information.

### Reporting

Use GA4 standard reports and Explorations to examine:
- Acquisition channels and source/medium.
- Landing-page and engagement patterns.
- Event counts and event sequences.
- The assessment-to-recommendation-to-shortlist journey.
- Resource click behaviour.
- Any identifiable AI referral traffic.

Verify event firing with test interactions. Account for GA4 processing/reporting delays when validating production reports.

**BigQuery is out of scope for the initial MVP.** Reconsider it only if a specific analytical requirement cannot reasonably be met with GA4 reporting and the separate GEO dataset.

## 4. GEO measurement requirements

### Prompt library

Create approximately 10–12 repeatable prompts in four categories:

1. General discovery.
2. Specific use cases.
3. Comparisons.
4. Evaluation and selection.

Include prompts that do not explicitly name PostHog, Amplitude, Mixpanel or Pendo. These help distinguish spontaneous platform mentions from responses prompted by named brands.

### Collection provider

Use the Gemini API for the initial collection. Keep the provider/model configurable where practical, but do not build multi-provider orchestration for the MVP.

### Required observation fields

Each collection record should preserve, where available:

- `prompt_id`
- Prompt category and exact prompt text.
- Provider.
- Model identifier.
- Run timestamp.
- Full response text.
- Cited URLs.
- Detected platform/product mentions.
- Collection status and error information.
- Available API metadata.
- A stable run/record identifier sufficient to trace the processed row to its raw source.

Record missing or unavailable values explicitly rather than fabricating them.

## 5. Storage and processing

### Raw layer

- Store GEO prompt-runner outputs under collected_geo_data/raw/.
- Append full collection results to JSONL.
- Preserve original response text and metadata.
- Do not overwrite raw observations during parsing or analysis.
- Keep API credentials in environment variables; never commit secrets.

### Processing layer

- Use Python in data_pipeline/ to parse, validate and structure JSONL records.
- Load processed GEO observations into DuckDB under collected_geo_data/processed/.
- Retain source/run identifiers so analytical rows can be traced to raw observations.
- Make processing repeatable and handle malformed or incomplete records without silently discarding them.

### Analytics engineering layer

Use dbt Core with the dbt-duckdb adapter. The dbt project will live under analytics_engineering/ and own analytical transformations, tests and model documentation.

Keep the model layers intentionally small:
- **Staging:** standardize source entities such as responses, mentions and citations.
- **Intermediate:** combine normalized entities into prompt/platform visibility measures.
- **Marts:** expose analytical outputs such as platform visibility, citation frequency and visibility by prompt category/run.

Use dbt tests for meaningful key, required-field and relationship checks. Avoid snapshots, complex incremental strategies and orchestration unless a demonstrated requirement justifies them.

### Initial GEO measures

Provide reproducible dbt models/SQL for:
- Platform/product mention frequency.
- Citation frequency and cited-domain/source patterns.
- Competitor presence.
- Results by prompt category.
- Results by provider/model and collection run, where applicable.

Define the counting unit clearly (for example, response-level presence versus raw mention count). Avoid mixing those measures.

### Local data and version control

- collected_geo_data/ is reserved for collected GEO prompt-runner data, not website content.
- Keep collected raw and processed data out of Git by default; preserve only directory placeholders such as .gitkeep where needed.
- Back up collected data separately. Do not treat Git history as the data backup.

## 6. Analytical separation and interpretation

GA4 visitor data and GEO prompt observations must remain separate datasets in the MVP.

The analysis may compare them descriptively where evidence permits, but must follow these rules:

- A prompt response is not a real-world search impression.
- A platform mention is not a referral click.
- A cited URL does not prove that a user visited that URL.
- GA4 source/medium data may identify some AI referrals, but attribution can be incomplete.
- Do not claim that GEO visibility caused website visits, engagement or conversions.
- State sample sizes, collection dates, model details and coverage limitations.

## 7. Reporting questions

The initial analysis should answer:

1. Which platforms appear in the collected AI responses?
2. How often does each platform appear at the response level?
3. Which URLs/domains are cited, and how does that vary by prompt category?
4. How does observed presence differ between unbranded discovery prompts and named comparison prompts?
5. Where do website visitors come from, based on available GA4 attribution?
6. How do visitors interact with the assessment, comparisons, recommendations and shortlist?
7. Is any AI referral traffic identifiable in GA4, and what engagement is observable for that traffic?
8. What are the data limitations and what should be tested next?

A separate dashboard is not required. dbt models/SQL outputs, concise tables and written findings are sufficient.

## 8. Quality and acceptance criteria

### Product
- [ ] The site builds and deploys successfully to GitHub Pages.
- [ ] All four platform profiles are available.
- [ ] Capability selection and comparison work.
- [ ] Recommendation logic responds to selected requirements.
- [ ] Visit-level shortlist behaviour works.
- [ ] Vendor resource links work.

### GA4
- [ ] All six required events fire on the intended interactions.
- [ ] Event parameters are consistent and contain no personally identifying information.
- [ ] Test events are visible in the appropriate GA4 debugging/reporting views.
- [ ] Reporting limitations and processing delays are documented.

### GEO and data
- [ ] The fixed prompt set executes through the Gemini API.
- [ ] Raw JSONL records preserve prompt, response, model, timestamp and status metadata.
- [ ] API failures and incomplete responses are recorded.
- [ ] Python processing creates queryable DuckDB records.
- [ ] Processed records can be traced to raw observations.
- [ ] dbt models produce reproducible analytical measures and meaningful tests pass.

### Documentation
- [ ] Setup and execution instructions are present.
- [ ] Analysis questions and methodology are documented.
- [ ] Findings include sample sizes and limitations.
- [ ] No unsupported claims about AI impressions, traffic causality or business impact are made.

## 9. Constraints and exclusions

- Initial effort cap: 30 hours.
- Astro + JavaScript product, hosted on GitHub Pages.
- GA4 for product analytics; BigQuery deferred.
- Gemini API as the initial GEO provider.
- Python processing, JSONL raw storage and DuckDB analytical storage.
- dbt Core + dbt-duckdb for analytical transformations.
- No custom backend, authentication, user accounts or database server.
- No standalone dashboard in the initial MVP.
- Prefer free/existing service tiers, subject to current terms and quotas.
- No multi-provider GEO system, paid-media simulation module or full marketing attribution platform in the initial scope.

## 10. Acceptance principle

The MVP is complete when the website works, the agreed events are verifiably instrumented, GEO observations are collected and preserved, processed records are queryable, and the analysis is reproducible and appropriately qualified. Demonstrating a GEO uplift is an experiment, not an acceptance requirement.
