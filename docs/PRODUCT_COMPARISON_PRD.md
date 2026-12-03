# Product Requirements Document — Analytics Platform Comparison

**Status:** Requirements baseline agreed; source research pilot completed on 2026-12-03  
**Product:** GEO-to-Product Journey Analytics — product comparison experience  
**Platforms in scope:** PostHog, Amplitude, Mixpanel and Pendo

## 1. Purpose

Build an independent, evidence-backed comparison tool that helps visitors identify and compare product analytics platforms based on their requirements, capabilities and practical considerations.

The experience is requirements-first, vendor-neutral and transparent. It does not produce a universal ranking, weighted score or automatic winner. The visitor chooses which capabilities matter and sees how each platform supports those capabilities.

## 2. Target users and problem

Visitors evaluating product analytics platforms may not know which capabilities they need, how vendor terminology differs, or whether a feature is included in the analytics product, limited by plan or supplied through a separate product/add-on.

The tool should explain capabilities in plain language and make evidence, limitations and uncertainty visible.

## 3. Platforms and scope

The initial comparison covers:
- PostHog
- Amplitude
- Mixpanel
- Pendo

Focus on product analytics and closely related functionality. Do not attempt to compare every product or module sold by each vendor.

## 4. Capability taxonomy

### Core analytics — Core
- Event analytics
- Funnels
- Retention analysis
- User segmentation

### User behaviour — Advanced
- User journeys
- Session replay
- Heatmaps

### Experimentation — Advanced
- A/B testing
- Feature flags

### Engagement — Advanced
- In-app guidance and onboarding
- Surveys and feedback

“In-app guidance and onboarding” means product onboarding for end users: product tours, walkthroughs, contextual tooltips, welcome guides and step-by-step instructions. It does not mean vendor implementation or customer onboarding.

### Data and integration — Advanced / Optional
- APIs
- Data export
- Data warehouse integration
- Third-party data integration

Core and Advanced are editorial groupings defined by this project, not vendor labels. Core describes foundational product-usage measurement capabilities; Advanced describes specialized capabilities that extend analytics into behavioural observation, experimentation, engagement or the data ecosystem. Core does not mean mandatory for every visitor.

## 5. Capability explanation

Each capability must have:
- **What it means:** plain-language definition.
- **Why it matters:** the decision or question it helps answer.
- **Example:** a short, practical scenario.

In the selector, show the capability name, Core/Advanced classification and a concise explanation affordance. Keep longer explanations expandable so the visitor is not overwhelmed.

## 6. Comparison experience

- Present the five capability categories.
- Let visitors select and deselect individual capabilities.
- Update the comparison table dynamically to show only selected capabilities.
- Compare the four platforms against the same selected requirements.
- Include source evidence and verification dates for assessments.
- Make partial support and plan/dependency limitations understandable.
- Do not calculate a numeric score, weighted score or generic winner.
- Do not force visitors to select from a long unstructured feature list.

### Support classifications

| Status | Meaning |
|---|---|
| Full | The product directly supports the capability as defined. |
| Partial | Some, but not all, of the defined functionality is supported, or meaningful limitations apply. |
| None | Available evidence confirms the product does not provide the capability. |
| Unknown | Evidence is insufficient to determine support. |

Unknown is not None. Assessments must consider plan restrictions, dependencies, separate products and add-ons. State meaningful limitations rather than hiding them behind a status label.

## 7. Vendor profile pages

Create one concise profile page for each platform, using the same section order:

1. Overview — what the product is and does.
2. Who it is for — intended users, teams and use cases.
3. Key capabilities — most important capabilities, organized using the five comparison categories.
4. How it works — how teams collect, explore and use product data.
5. Integrations — important data sources and ecosystem connections.
6. Pricing — pricing model and relevant plan considerations.
7. Further information — official product, documentation and pricing links.

Profiles are brief overviews, not exhaustive reviews or company histories. Reuse evidence and capability assessments from the comparison dataset. Distinguish capabilities native to the analytics product from separate products, add-ons or subscriptions. Pricing claims must carry a verification date.

## 8. Methodology and evidence

Prioritize:
1. Official product and feature pages.
2. Official technical documentation.
3. Official integration documentation.
4. Official pricing and plan pages.

For each assessment, retain at minimum:
- vendor and capability identifiers;
- support classification;
- concise evidence statement;
- source URL;
- date collected;
- date last verified;
- plan/dependency notes;
- verification status.

Use public evidence only. If evidence is ambiguous or missing, use Unknown rather than infer support. Existence of a feature does not establish its quality or suitability. The MVP does not include comprehensive hands-on product testing or performance benchmarking.

The project policy is to review sources monthly once the refresh process is implemented. A first collection establishes the baseline; later refreshes detect changes. Do not represent a monthly review as completed until a run is recorded.

Independence policy: no paid placement, sponsored rankings, preferential treatment or vendor influence over results.

## 9. Automated source collection and review

Keep implementation small:
- One source configuration file.
- One Python collection workflow.
- HTTP retrieval first; use browser rendering only when required for meaningful content.
- Preserve dated source captures and collection metadata in the private project repository, subject to source-site terms and access restrictions.
- Extract relevant text and candidate evidence.
- Run automated checks for retrieval status, usable content, required fields, capability mapping, evidence URL presence, allowed status values and unexpected changes.
- Compare with the prior approved dataset.
- Automatically accept routine, validated updates only where extraction and change checks are reliable.
- Flag missing, conflicting, ambiguous or material changes for exception review.
- Retain the last approved dataset if collection or validation fails.

Automated tests check structure and consistency; they do not prove that every vendor claim has been interpreted correctly.

## 10. Non-functional requirements and constraints

- Minimalist, Google-inspired visual language; simple navigation, whitespace, restrained colour and clear hierarchy.
- Astro + JavaScript, hosted on GitHub Pages.
- Keep code and data structures straightforward and explainable.
- Avoid a custom backend, authentication, user accounts, review application, orchestration platform or additional database.
- Use DuckDB for analytical storage where needed.
- Preserve evidence provenance and verification dates.
- Do not publish full vendor HTML or copyrighted content on a public site. The repository is currently private; any archival still must respect terms and access restrictions.
- Initial project effort cap remains 30 hours. This PRD does not authorize scope expansion.

## 11. Acceptance criteria

- [ ] Four vendor profiles use the same concise structure.
- [ ] Five capability categories and the agreed capability list are represented.
- [ ] Capability definitions explain what, why and example.
- [ ] Visitor can select/deselect capabilities.
- [ ] Comparison table updates to show selected capabilities only.
- [ ] Support states use Full, Partial, None and Unknown with the agreed meanings.
- [ ] Evidence links, verification dates and limitations are visible.
- [ ] No numerical score or universal winner is produced.
- [ ] Methodology explains editorial Core/Advanced grouping, evidence hierarchy, monthly review policy, limitations and independence.
- [ ] Monthly source refresh has automated quality checks and exception handling.
- [ ] Pricing and feature dependencies are not presented without evidence.
