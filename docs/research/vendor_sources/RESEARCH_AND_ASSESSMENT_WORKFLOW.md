# Vendor research and assessment workflow

This document defines the shared process for completing the four-vendor capability comparison. It is a workflow, not a set of assessments. No capability statuses are assigned here.

## Scope

Assess all 15 capabilities for each of the four vendors, for **60 vendor-capability assessments** total:

| Category | Capabilities |
|---|---|
| Core analytics | Event analytics; Funnels; Retention analysis; User segmentation |
| User behaviour | User journeys; Session replay; Heatmaps |
| Experimentation | A/B testing; Feature flags |
| Engagement | In-app guidance and onboarding; Surveys and feedback |
| Data and integration | APIs; Data export; Data warehouse integration; Third-party data integration |

The capability definitions and category names remain those in the [comparison PRD](../../PRODUCT_COMPARISON_PRD.md). Do not expand or reinterpret the catalogue during research without an explicit requirements change.

## Research method

Use the same targeted research sequence for each vendor:

1. Start with the vendor’s consolidated product overview and pricing/plan pages. The [starting-page index](README.md#consolidated-research-starting-pages) records the current discovery links and any URL redirects or access problems.
2. Map what those pages say to each of the 15 capabilities. Record direct evidence, indirect/related evidence, and gaps separately.
3. Follow gaps only where necessary to establish capability behavior, plan restrictions, dependencies, or product boundaries. Prioritize official product documentation, feature pages, technical documentation, integration documentation, and pricing/plan material.
4. Do not crawl every documentation page indiscriminately. Use targeted official sources to resolve a named question; stop when evidence is sufficient or record the unresolved question.
5. Preserve source provenance for every claim: vendor/source ID, URL and final URL when redirected, access date, capture date and original HTML hash when captured, extraction artifact and block references when applicable. Keep evidence references attributed to the correct vendor.
6. Complete one assessment row for every capability, including rows where evidence remains insufficient. An empty row is not a substitute for `Unknown` with an explanation of the gap.

Consolidated pages are discovery starting points, not sufficient evidence by default. A marketing statement or feature name does not establish technical behavior on its own. The December 3 pilot snapshots remain historical evidence and must not be silently overwritten or rewritten as new pages are reviewed.

Use these evidence distinctions consistently: **direct evidence** describes the capability's behavior explicitly; **indirect evidence** is a related mention, link, or use case that does not establish the complete capability; an **evidence gap** means the targeted sources did not resolve the question. A gap is not evidence that the capability is absent.

## Sequential vendor work plan

Complete one vendor's full 15-capability assessment before moving to the next vendor, in this order:

| Sequence | Vendor | Required coverage |
|---:|---|---:|
| 1 | PostHog | 15 capabilities |
| 2 | Amplitude | 15 capabilities |
| 3 | Mixpanel | 15 capabilities |
| 4 | Pendo | 15 capabilities |
| | **Combined** | **60 assessments** |

For each vendor, complete targeted research, evidence recording, capability decisions, and review of unresolved questions across all 15 capabilities before starting the next vendor. Apply the same capability definitions, evidence standards, status rules, product-boundary rules, and provenance requirements throughout.

Keep sources, evidence records, conclusions, and unresolved questions separated by vendor so every statement is attributable to the correct product.

After all four vendor assessments are complete, perform one consolidated validation across the complete 60-row set.

## Assessment fields and decision rules

For every vendor-capability pair, record:

- **Status:** `Full`, `Partial`, `None`, or `Unknown`.
- **Actual vendor tier and availability:** preserve the vendor’s own plan/tier names and state availability or limits where evidence supports it.
- **Delivery boundary:** distinguish native functionality, a first-party module, a separate product, a paid add-on/subscription, and a third-party integration. Do not collapse these into a generic “supported” statement.
- **Explanation and limitations:** concise, capability-specific language that describes the evidence-supported behavior and material constraints.
- **Evidence:** supporting evidence-record references and direct source links/provenance.
- **Open questions:** state what could not be resolved when evidence is insufficient or ambiguous.

Apply the agreed meanings consistently:

- **Full** means the capability as defined by the project is directly available within the stated product boundary. Requiring a paid tier does not by itself reduce `Full` to `Partial`.
- **Partial** means evidence shows that only some of the defined capability is provided, or that a material functional limitation applies. A paid-tier requirement alone is not a reason for `Partial`.
- **None** is allowed only when evidence supports absence within a clearly stated product boundary. Silence on a page is not evidence of absence.
- **Unknown** means the evidence is insufficient to decide. `Unknown` is not `None`.

Retain actual vendor tier labels. Distinguish separately sold products and add-ons from ordinary plan entitlements. Do not infer technical functionality solely from marketing wording, invent status values, use numeric scores or weighted rankings, or produce an automatic winner.

## Consolidated validation after four assessments

Once all 60 assessments are drafted, run one shared validation pass to confirm:

1. All four vendors have all 15 capabilities, grouped under the same five categories.
2. Status definitions and the `Unknown`/`None` distinction were applied consistently.
3. Plan names and availability reflect source wording; a paid tier alone was not treated as partial functionality.
4. Native functionality, first-party modules, separate products/add-ons/subscriptions, and third-party integrations are distinguished consistently.
5. Every assessment has concise reasoning and traceable evidence references/source links; unsupported statements are removed or marked unresolved.
6. Sources, evidence, and conclusions are attributed to the correct vendor; redirects, access dates, and capture/extraction provenance are retained where applicable.
7. Historical December 3 research remains identifiable as historical and has not been silently replaced.
8. No numeric score, weighted ranking, or automatic winner has been introduced.

Keep the eventual comparison interface concise: show status and availability tier directly, with supporting evidence and limitations available on demand.

