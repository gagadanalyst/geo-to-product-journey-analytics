# Evidence record schema proposal

**Status:** Design proposal; not a pipeline contract or implementation.

This proposal describes a small, provenance-first JSON record for evidence used by the GEO-to-Product Journey Analytics project. It follows the five categories and 15 capabilities in [the PRD](../PRODUCT_COMPARISON_PRD.md) and the source limitations recorded in the [vendor research snapshots](vendor_sources/README.md) and [vendor source pilot](../vendor-source-pilot/README.md).

An evidence record stores one source observation mapped to one project capability. It does **not** store a final capability support classification. If one source passage is relevant to multiple capabilities, create separate records that reuse the source metadata and block references, with a distinct `record_id` and capability mapping for each.

## Separation of evidence, interpretation and assessment

The record has four distinct conceptual layers:

1. **Source** identifies the captured page and original HTML capture provenance.
2. **Extraction** identifies the exact extracted JSONL artifact. Block indexes address this artifact, not original HTML nodes.
3. **Evidence** records a concise source-faithful observation, an optional short excerpt, an evidence type and one or more block references.
4. **Interpretation** maps the observation to the project taxonomy and records product/module boundaries, scoped access conditions, dependencies, relevance and open questions.

`support` is an evidence type meaning the source describes a capability-related function. It does not mean the capability is fully supported. Likewise, `limitation`, `dependency` and `context` describe evidence, not final product statuses.

`source.original_html_sha256` identifies the original captured HTML. The separate `extraction` object identifies the exact JSONL artifact whose block indexes are cited. These hashes and provenance must not be substituted for one another.

Final capability assessments should be a separate future object. It may reference multiple evidence record IDs for the same vendor and capability, including supporting, limiting, conflicting and contextual records. No score or weight is proposed. A later assessment can explain how it reconciles source recency, product boundaries, plan conditions and unresolved conflicts. Absence of evidence in one page must not become evidence of absence from a vendor’s product.

## Proposed JSON Schema

The schema below remains the single authoritative schema definition. The repository validator checks this embedded schema and the examples in this document; it does not ingest evidence records.

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "GEO-to-Product Journey Analytics evidence record",
  "type": "object",
  "additionalProperties": false,
  "required": ["schema_version", "record_id", "vendor_id", "source", "extraction", "evidence", "interpretation"],
  "properties": {
    "schema_version": { "type": "integer", "const": 1 },
    "record_id": {
      "type": "string",
      "pattern": "^ev-[a-z0-9][a-z0-9-]*$"
    },
    "vendor_id": {
      "type": "string",
      "enum": ["posthog", "amplitude", "mixpanel", "pendo"]
    },
    "source": { "$ref": "#/$defs/source" },
    "extraction": { "$ref": "#/$defs/extraction" },
    "evidence": { "$ref": "#/$defs/evidence" },
    "interpretation": { "$ref": "#/$defs/interpretation" },
    "recorded_at": {
      "type": "string",
      "format": "timezone-date-time"
    }
  },
  "$defs": {
    "source": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "source_id",
        "title",
        "url",
        "accessed_on",
        "captured_at",
        "original_html_sha256"
      ],
      "properties": {
        "source_id": { "type": "string", "minLength": 1 },
        "title": { "type": "string", "minLength": 1 },
        "url": { "type": "string", "format": "http-uri" },
        "final_url": {
          "anyOf": [
            { "type": "string", "format": "http-uri" },
            { "type": "null" }
          ]
        },
        "accessed_on": { "type": "string", "format": "date" },
        "captured_at": { "type": "string", "format": "timezone-date-time" },
        "page_updated_at": {
          "anyOf": [
            { "type": "string", "format": "date" },
            { "type": "null" }
          ]
        },
        "original_html_sha256": {
          "type": "string",
          "pattern": "^[a-f0-9]{64}$"
        }
      }
    },
    "extraction": {
      "type": "object",
      "additionalProperties": false,
      "required": ["run_id", "extractor_name", "extractor_version", "output_filename", "jsonl_sha256"],
      "properties": {
        "run_id": { "type": "string", "minLength": 1 },
        "extractor_name": { "type": "string", "minLength": 1 },
        "extractor_version": { "type": ["string", "null"] },
        "output_filename": { "type": "string", "minLength": 1 },
        "jsonl_sha256": {
          "type": "string",
          "pattern": "^[a-f0-9]{64}$"
        }
      }
    },
    "block_reference": {
      "type": "object",
      "additionalProperties": false,
      "required": ["block_index"],
      "properties": {
        "block_index": { "type": "integer", "minimum": 0 },
        "block_type": {
          "type": ["string", "null"],
          "enum": [
            "heading_h1", "heading_h2", "heading_h3", "heading_h4", "heading_h5", "heading_h6",
            "paragraph", "list_item", "table_cell", "table_header", "link", "button", null
          ]
        },
        "semantic_scope": {
          "type": ["string", "null"],
          "enum": ["article", "main", "body", "document", null]
        },
        "ancestor_path": {
          "type": "array",
          "minItems": 1,
          "items": { "type": "string" }
        },
        "group_id": { "type": ["string", "null"] },
        "responsive_context": {
          "type": ["string", "null"],
          "enum": ["desktop", "mobile", "tablet", "phone", null]
        }
      }
    },
    "evidence": {
      "type": "object",
      "additionalProperties": false,
      "required": ["evidence_type", "source_observation", "references"],
      "properties": {
        "evidence_type": {
          "type": "string",
          "enum": ["support", "limitation", "dependency", "context"]
        },
        "source_observation": {
          "type": "object",
          "additionalProperties": false,
          "required": ["summary"],
          "properties": {
            "summary": { "type": "string", "minLength": 1 },
            "verbatim_excerpt": { "type": "string", "minLength": 1 }
          }
        },
        "references": {
          "type": "array",
          "minItems": 1,
          "items": { "$ref": "#/$defs/block_reference" }
        }
      }
    },
    "capability_mapping": {
      "type": "object",
      "additionalProperties": false,
      "required": ["capability_id", "category_id"],
      "properties": {
        "capability_id": {
          "type": "string",
          "enum": [
            "event_analytics", "funnels", "retention_analysis", "user_segmentation",
            "user_journeys", "session_replay", "heatmaps", "ab_testing", "feature_flags",
            "in_app_guidance_onboarding", "surveys_feedback", "apis", "data_export",
            "data_warehouse_integration", "third_party_data_integration"
          ]
        },
        "category_id": {
          "type": "string",
          "enum": ["core_analytics", "user_behaviour", "experimentation", "engagement", "data_and_integration"]
        },
        "mapping_note": { "type": "string" }
      },
      "oneOf": [
        { "properties": { "capability_id": { "const": "event_analytics" }, "category_id": { "const": "core_analytics" } } },
        { "properties": { "capability_id": { "const": "funnels" }, "category_id": { "const": "core_analytics" } } },
        { "properties": { "capability_id": { "const": "retention_analysis" }, "category_id": { "const": "core_analytics" } } },
        { "properties": { "capability_id": { "const": "user_segmentation" }, "category_id": { "const": "core_analytics" } } },
        { "properties": { "capability_id": { "const": "user_journeys" }, "category_id": { "const": "user_behaviour" } } },
        { "properties": { "capability_id": { "const": "session_replay" }, "category_id": { "const": "user_behaviour" } } },
        { "properties": { "capability_id": { "const": "heatmaps" }, "category_id": { "const": "user_behaviour" } } },
        { "properties": { "capability_id": { "const": "ab_testing" }, "category_id": { "const": "experimentation" } } },
        { "properties": { "capability_id": { "const": "feature_flags" }, "category_id": { "const": "experimentation" } } },
        { "properties": { "capability_id": { "const": "in_app_guidance_onboarding" }, "category_id": { "const": "engagement" } } },
        { "properties": { "capability_id": { "const": "surveys_feedback" }, "category_id": { "const": "engagement" } } },
        { "properties": { "capability_id": { "const": "apis" }, "category_id": { "const": "data_and_integration" } } },
        { "properties": { "capability_id": { "const": "data_export" }, "category_id": { "const": "data_and_integration" } } },
        { "properties": { "capability_id": { "const": "data_warehouse_integration" }, "category_id": { "const": "data_and_integration" } } },
        { "properties": { "capability_id": { "const": "third_party_data_integration" }, "category_id": { "const": "data_and_integration" } } }
      ]
    },
    "product_scope": {
      "type": "object",
      "additionalProperties": false,
      "required": ["relationship", "source_reference_indexes"],
      "properties": {
        "product_name": { "type": ["string", "null"] },
        "module_name": { "type": ["string", "null"] },
        "relationship": {
          "type": "string",
          "enum": ["core_product", "module", "separate_product", "add_on", "subscription", "unclear", "not_stated"]
        },
        "source_reference_indexes": {
          "type": "array",
          "minItems": 1,
          "items": { "type": "integer", "minimum": 0 }
        }
      }
    },
    "access_condition": {
      "type": "object",
      "additionalProperties": false,
      "required": ["scope", "access_state", "source_reference_indexes"],
      "properties": {
        "scope": { "type": "string", "minLength": 1 },
        "plan_name": { "type": ["string", "null"] },
        "access_state": {
          "type": "string",
          "enum": ["available", "limited", "unavailable", "add_on", "custom", "not_stated", "not_applicable"]
        },
        "condition": { "type": ["string", "null"] },
        "source_reference_indexes": {
          "type": "array",
          "minItems": 1,
          "items": { "type": "integer", "minimum": 0 }
        }
      }
    },
    "dependency": {
      "type": "object",
      "additionalProperties": false,
      "required": ["name", "dependency_type", "relationship", "source_reference_indexes"],
      "properties": {
        "name": { "type": "string", "minLength": 1 },
        "dependency_type": {
          "type": "string",
          "enum": ["plan", "add_on", "role", "integration", "configuration", "event_data", "subscription", "other"]
        },
        "relationship": {
          "type": "string",
          "enum": ["required", "optional", "included_with", "mentioned", "unclear", "not_stated"]
        },
        "source_reference_indexes": {
          "type": "array",
          "minItems": 1,
          "items": { "type": "integer", "minimum": 0 }
        }
      }
    },
    "interpretation": {
      "type": "object",
      "additionalProperties": false,
      "required": ["capability_mapping", "relevance"],
      "properties": {
        "capability_mapping": { "$ref": "#/$defs/capability_mapping" },
        "relevance": {
          "type": "string",
          "enum": ["direct", "related", "insufficient", "ambiguous"]
        },
        "product_scope": { "$ref": "#/$defs/product_scope" },
        "access_conditions": {
          "type": "array",
          "minItems": 1,
          "items": { "$ref": "#/$defs/access_condition" }
        },
        "dependencies": {
          "type": "array",
          "minItems": 1,
          "items": { "$ref": "#/$defs/dependency" }
        },
        "analyst_note": { "type": "string" },
        "open_questions": {
          "type": "array",
          "minItems": 1,
          "items": { "type": "string" }
        }
      }
    }
  }
}
```

## Field definitions

### Record and source fields

| Field | Required? | Type / allowed values | Meaning |
|---|---|---|---|
| `record_id` | Yes | String matching `ev-...` | Stable identifier for this evidence-to-capability mapping. Repeated use of the same source for another capability gets another record ID. |
| `schema_version` | Yes | Integer; currently `1` | Version of this proposed record shape and its canonical capability IDs. |
| `vendor_id` | Yes | `posthog`, `amplitude`, `mixpanel`, `pendo` | Project vendor key, not a product name. |
| `source.source_id` | Yes | String | Exact vendor/source ID from the extracted record. |
| `source.title` | Yes | String | Source title as captured. |
| `source.url` | Yes | URI string | Requested/source URL from capture metadata. |
| `source.final_url` | No | URI string or null | Final response URL from metadata, when available. |
| `source.accessed_on` | Yes | ISO date | Date the page was accessed; use the capture date for these records. |
| `source.captured_at` | Yes | ISO date-time | Original UTC collection timestamp from capture metadata. |
| `source.page_updated_at` | No | ISO date or null | Vendor-stated page update date; null means no date was stated in the reviewed capture. |
| `source.original_html_sha256` | Yes | 64 lowercase hex characters | Hash copied from original capture metadata, preserving the link to the exact local HTML response. |
| `recorded_at` | No | ISO date-time | When this evidence record was authored or revised; distinct from source capture time. |

### Extraction artifact fields

Original HTML provenance belongs in `source`; provenance for the JSONL used by block references belongs in the separate `extraction` object.

| Field | Required? | Type / allowed values | Meaning |
|---|---|---|---|
| `extraction.run_id` | Yes | String | Timestamped extraction-run directory identifier. |
| `extraction.extractor_name` | Yes | String | Script or tool name used for extraction. |
| `extraction.extractor_version` | Yes | String or null | Version declared by the extractor. Use null if the existing implementation has no declared version; do not infer one from a filename or run date. |
| `extraction.output_filename` | Yes | String | JSONL filename containing the referenced `text_blocks`. |
| `extraction.jsonl_sha256` | Yes | 64 lowercase hex characters | SHA-256 of the exact JSONL file bytes, including line endings. This identifies the index space for all block references. |

For the examples below, the artifact is `~/.local/share/geo-product-source-pilot/extraction-run-20261203T175819.688128Z/vendor_page_text.jsonl`. Its run ID is `extraction-run-20261203T175819.688128Z`, filename is `vendor_page_text.jsonl`, and SHA-256 is `d6f0039ebb7c6b45033eefad2760b5e81a82caf319c6b53fa1e6e8dbd58a7aa9`. The hash was calculated over the file's exact bytes. The inspected extractor at `collector/src/extract_vendor_page_text.py` declares no version, so `extractor_version` is null; a version must not be inferred from its filename or run date.

### Evidence fields

| Field | Required? | Type / allowed values | Meaning |
|---|---|---|---|
| `evidence.evidence_type` | Yes | `support`, `limitation`, `dependency`, `context` | Kind of source observation. It is not an assessment result. |
| `evidence.source_observation.summary` | Yes | String | Concise source-faithful paraphrase; keep interpretation and capability conclusions out. |
| `evidence.source_observation.verbatim_excerpt` | No | String | Short exact excerpt if needed. Prefer paraphrase and quote only the minimal wording required. |
| `evidence.references` | Yes | Non-empty array of block references | One or more extracted blocks that support the observation. This supports a single observation spread across adjacent blocks without losing provenance. |
| `block_reference.block_index` | Yes | Non-negative integer | Zero-based index in `text_blocks` for the cited source record within the exact extraction artifact identified by `extraction`. It is not an HTML node index. |
| `block_reference.block_type` | No | Extractor block type or null | Captured type such as `paragraph`, `list_item`, `link`, or `heading_h2`. |
| `block_reference.semantic_scope` | No | `article`, `main`, `body`, `document`, or null | Scope recorded by the extractor. |
| `block_reference.ancestor_path` | No | Array of strings | Source markup ancestry for page/module/group context, when present. |
| `block_reference.group_id` | No | String or null | Extractor group identifier, such as a Mixpanel plan card. |
| `block_reference.responsive_context` | No | `desktop`, `mobile`, `tablet`, `phone`, or null | Captured responsive variant; do not treat responsive copies as independent corroboration. |

### Interpretation fields

| Field | Required? | Type / allowed values | Meaning |
|---|---|---|---|
| `interpretation.capability_mapping.capability_id` | Yes | One of 15 IDs below | Project capability to which this source observation is being mapped. |
| `interpretation.capability_mapping.category_id` | Yes | One of five category IDs below | Project category containing the capability. |
| `interpretation.capability_mapping.mapping_note` | No | String | Short rationale when the source wording and capability name differ. |
| `interpretation.relevance` | Yes | `direct`, `related`, `insufficient`, `ambiguous` | How directly the observation bears on the mapped capability. These are evidence relevance labels, not product support statuses. |
| `interpretation.product_scope` | No | Object | If present, requires a `relationship` and one or more source reference indexes. Names the product/module boundary the observation concerns. `module` means a named product area, not a claim about separate packaging. Use `unclear` or `not_stated` instead of assuming packaging. |
| `interpretation.access_conditions` | No | Non-empty array when present | Include only when a scoped plan, role, subscription or usage condition is stated or a specific boundary is being tracked as not stated. States apply only to the named scope, not overall capability support. |
| `interpretation.dependencies` | No | Non-empty array when present | Include only for a source-named or explicitly unresolved plan, add-on, role, integration, configuration, event-data or subscription dependency. Do not create a dependency merely because a page is silent. |
| `interpretation.analyst_note` | No | String | Clearly marked interpretation that does not belong in the source summary. |
| `interpretation.open_questions` | No | Array of strings | Follow-up needed to resolve scope, entitlement, meaning or conflicting evidence. |

When `product_scope`, an access condition or a dependency is present, its `source_reference_indexes` must be non-empty and must refer to block indexes also listed in `evidence.references`. The JSON Schema enforces non-empty reference arrays, but cannot portably enforce this cross-field membership rule; a future Python validator must check it and verify that each `capability_id` belongs to its declared `category_id`. Empty optional arrays should be omitted rather than emitted.

`access_state` is scoped to the named operation/plan condition: `unavailable` requires an explicit source statement of unavailability; `not_stated` means the reviewed source does not resolve that boundary; `not_applicable` means the access dimension does not apply. `available`, `limited`, `add_on` and `custom` also describe only that scoped condition. They are not capability support classifications. For product and dependency `relationship`, `unclear` means the source gives ambiguous or conflicting boundary clues; `not_stated` means no boundary is stated. `mentioned` records a dependency named by the source without claiming it is required or optional.

### Category and capability identifiers

These 15 machine-readable capability IDs are the proposed **canonical IDs for schema version 1**, subject to the existing PRD catalogue remaining unchanged. Display labels are separate and should be used in human-facing text. The category IDs and labels are likewise schema keys and display labels, not vendor terminology.

| Category ID | Category display label | Capability ID | Capability display label |
|---|---|---|---|
| `core_analytics` | Core analytics | `event_analytics` | Event analytics |
| `core_analytics` | Core analytics | `funnels` | Funnels |
| `core_analytics` | Core analytics | `retention_analysis` | Retention analysis |
| `core_analytics` | Core analytics | `user_segmentation` | User segmentation |
| `user_behaviour` | User behaviour | `user_journeys` | User journeys |
| `user_behaviour` | User behaviour | `session_replay` | Session replay |
| `user_behaviour` | User behaviour | `heatmaps` | Heatmaps |
| `experimentation` | Experimentation | `ab_testing` | A/B testing |
| `experimentation` | Experimentation | `feature_flags` | Feature flags |
| `engagement` | Engagement | `in_app_guidance_onboarding` | In-app guidance and onboarding |
| `engagement` | Engagement | `surveys_feedback` | Surveys and feedback |
| `data_and_integration` | Data and integration | `apis` | APIs |
| `data_and_integration` | Data and integration | `data_export` | Data export |
| `data_and_integration` | Data and integration | `data_warehouse_integration` | Data warehouse integration |
| `data_and_integration` | Data and integration | `third_party_data_integration` | Third-party data integration |

## Example records

These examples use the validated JSONL at `~/.local/share/geo-product-source-pilot/extraction-run-20261203T175819.688128Z/vendor_page_text.jsonl`. Block indexes are zero-based. `source_observation.summary` paraphrases the cited blocks; no example assigns an overall capability status.

```json
[
  {
    "schema_version": 1,
    "record_id": "ev-posthog-event-analytics-001",
    "vendor_id": "posthog",
    "source": {
      "source_id": "posthog_com_docs_product-analytics-f725afa2f475",
      "title": "Product analytics - Docs - PostHog",
      "url": "https://posthog.com/docs/product-analytics",
      "final_url": "https://posthog.com/docs/product-analytics",
      "accessed_on": "2026-12-03",
      "captured_at": "2026-12-03T17:23:50.371258+00:00",
      "page_updated_at": null,
      "original_html_sha256": "ad5b5d83975a57837dc81becd1af2e71ba1daaa35ba81b4160ef1ff7df4ace7a"
    },
    "extraction": {
      "run_id": "extraction-run-20261203T175819.688128Z",
      "extractor_name": "collector/src/extract_vendor_page_text.py",
      "extractor_version": null,
      "output_filename": "vendor_page_text.jsonl",
      "jsonl_sha256": "d6f0039ebb7c6b45033eefad2760b5e81a82caf319c6b53fa1e6e8dbd58a7aa9"
    },
    "evidence": {
      "evidence_type": "support",
      "source_observation": {
        "summary": "The page describes using captured and custom events to explore product adoption, conversion and retention with standard analytics views."
      },
      "references": [
        { "block_index": 1, "block_type": "paragraph", "semantic_scope": "article" },
        { "block_index": 18, "block_type": "paragraph", "semantic_scope": "article" }
      ]
    },
    "interpretation": {
      "capability_mapping": {
        "capability_id": "event_analytics",
        "category_id": "core_analytics"
      },
      "relevance": "direct",
      "product_scope": {
        "product_name": "PostHog",
        "module_name": "Product Analytics",
        "relationship": "module",
        "source_reference_indexes": [1, 18]
      },
      "open_questions": ["The page does not establish plan-specific event limits."]
    }
  },
  {
    "schema_version": 1,
    "record_id": "ev-posthog-ab-testing-context-001",
    "vendor_id": "posthog",
    "source": {
      "source_id": "posthog_com_docs_product-analytics-f725afa2f475",
      "title": "Product analytics - Docs - PostHog",
      "url": "https://posthog.com/docs/product-analytics",
      "final_url": "https://posthog.com/docs/product-analytics",
      "accessed_on": "2026-12-03",
      "captured_at": "2026-12-03T17:23:50.371258+00:00",
      "page_updated_at": null,
      "original_html_sha256": "ad5b5d83975a57837dc81becd1af2e71ba1daaa35ba81b4160ef1ff7df4ace7a"
    },
    "extraction": {
      "run_id": "extraction-run-20261203T175819.688128Z",
      "extractor_name": "collector/src/extract_vendor_page_text.py",
      "extractor_version": null,
      "output_filename": "vendor_page_text.jsonl",
      "jsonl_sha256": "d6f0039ebb7c6b45033eefad2760b5e81a82caf319c6b53fa1e6e8dbd58a7aa9"
    },
    "evidence": {
      "evidence_type": "context",
      "source_observation": {
        "summary": "The page mentions seeing users' feature-flag exposure and measuring experiment results while investigating analytics insights."
      },
      "references": [
        { "block_index": 2, "block_type": "paragraph", "semantic_scope": "article" }
      ]
    },
    "interpretation": {
      "capability_mapping": {
        "capability_id": "ab_testing",
        "category_id": "experimentation",
        "mapping_note": "The source mentions experiment results but does not describe experiment setup or testing mechanics."
      },
      "relevance": "insufficient",
      "product_scope": {
        "product_name": "PostHog",
        "module_name": "Product Analytics; experiments are referenced",
        "relationship": "unclear",
        "source_reference_indexes": [2]
      },
      "access_conditions": [
        {
          "scope": "Experiment functionality referenced from Product Analytics",
          "plan_name": null,
          "access_state": "not_stated",
          "condition": null,
          "source_reference_indexes": [2]
        }
      ],
      "open_questions": ["Does this page's reference establish a native experimentation capability, and what plan or product boundary applies?"]
    }
  },
  {
    "schema_version": 1,
    "record_id": "ev-amplitude-view-access-001",
    "vendor_id": "amplitude",
    "source": {
      "source_id": "www_amplitude_com_docs_analytics_product-analytics-b3ab52d8e44f",
      "title": "Out-of-the-box Product Analytics | Amplitude Docs",
      "url": "https://www.amplitude.com/docs/analytics/product-analytics",
      "final_url": "https://www.amplitude.com/docs/analytics/product-analytics",
      "accessed_on": "2026-12-03",
      "captured_at": "2026-12-03T17:23:50.985111+00:00",
      "page_updated_at": null,
      "original_html_sha256": "b41acff8b002c149fbe64d1d50638daf186ebb09c640a70bc6f0c56f809d2a2d"
    },
    "extraction": {
      "run_id": "extraction-run-20261203T175819.688128Z",
      "extractor_name": "collector/src/extract_vendor_page_text.py",
      "extractor_version": null,
      "output_filename": "vendor_page_text.jsonl",
      "jsonl_sha256": "d6f0039ebb7c6b45033eefad2760b5e81a82caf319c6b53fa1e6e8dbd58a7aa9"
    },
    "evidence": {
      "evidence_type": "limitation",
      "source_observation": {
        "summary": "The page describes four Product Analytics views with shared filters and segmentation controls, says the feature supports all plans, and limits creating or updating views to Growth or Enterprise users with an Administrator or Manager role."
      },
      "references": [
        { "block_index": 5, "block_type": "paragraph", "semantic_scope": "article" },
        { "block_index": 8, "block_type": "paragraph", "semantic_scope": "article" },
        { "block_index": 19, "block_type": "paragraph", "semantic_scope": "article" },
        { "block_index": 20, "block_type": "paragraph", "semantic_scope": "article" }
      ]
    },
    "interpretation": {
      "capability_mapping": {
        "capability_id": "user_segmentation",
        "category_id": "core_analytics",
        "mapping_note": "The same page describes shared filtering and segmentation controls for the views."
      },
      "relevance": "direct",
      "product_scope": {
        "product_name": "Amplitude Product Analytics",
        "module_name": "Views",
        "relationship": "module",
        "source_reference_indexes": [5, 19, 20]
      },
      "access_conditions": [
        {
          "scope": "Create or update views",
          "plan_name": "Growth or Enterprise",
          "access_state": "limited",
          "condition": "Administrator or Manager role is required.",
          "source_reference_indexes": [20]
        },
        {
          "scope": "Read or use prebuilt views on plans below Growth",
          "plan_name": null,
          "access_state": "not_stated",
          "condition": null,
          "source_reference_indexes": [8, 19, 20]
        }
      ],
      "open_questions": ["Can users on plans below Growth view or use the prebuilt views?"]
    }
  },
  {
    "schema_version": 1,
    "record_id": "ev-amplitude-onboarding-funnel-001",
    "vendor_id": "amplitude",
    "source": {
      "source_id": "www_amplitude_com_docs_analytics_product-analytics-b3ab52d8e44f",
      "title": "Out-of-the-box Product Analytics | Amplitude Docs",
      "url": "https://www.amplitude.com/docs/analytics/product-analytics",
      "final_url": "https://www.amplitude.com/docs/analytics/product-analytics",
      "accessed_on": "2026-12-03",
      "captured_at": "2026-12-03T17:23:50.985111+00:00",
      "page_updated_at": null,
      "original_html_sha256": "b41acff8b002c149fbe64d1d50638daf186ebb09c640a70bc6f0c56f809d2a2d"
    },
    "extraction": {
      "run_id": "extraction-run-20261203T175819.688128Z",
      "extractor_name": "collector/src/extract_vendor_page_text.py",
      "extractor_version": null,
      "output_filename": "vendor_page_text.jsonl",
      "jsonl_sha256": "d6f0039ebb7c6b45033eefad2760b5e81a82caf319c6b53fa1e6e8dbd58a7aa9"
    },
    "evidence": {
      "evidence_type": "support",
      "source_observation": {
        "summary": "The Onboarding view is a conversion funnel built from configured events, with properties available to break down conversion."
      },
      "references": [
        { "block_index": 26, "block_type": "heading_h3", "semantic_scope": "article" },
        { "block_index": 27, "block_type": "paragraph", "semantic_scope": "article" },
        { "block_index": 28, "block_type": "paragraph", "semantic_scope": "article" },
        { "block_index": 50, "block_type": "paragraph", "semantic_scope": "article" },
        { "block_index": 51, "block_type": "paragraph", "semantic_scope": "article" }
      ]
    },
    "interpretation": {
      "capability_mapping": {
        "capability_id": "funnels",
        "category_id": "core_analytics"
      },
      "relevance": "direct",
      "product_scope": {
        "product_name": "Amplitude Product Analytics",
        "module_name": "Onboarding view",
        "relationship": "module",
        "source_reference_indexes": [26, 27, 28, 50, 51]
      },
      "open_questions": ["The source describes the onboarding funnel but does not establish plan access for all view operations."]
    }
  },
  {
    "schema_version": 1,
    "record_id": "ev-mixpanel-free-event-limit-001",
    "vendor_id": "mixpanel",
    "source": {
      "source_id": "mixpanel_com_pricing-d60b76cc9738",
      "title": "Mixpanel Pricing: Find Your Plan & Get Started | Mixpanel",
      "url": "https://mixpanel.com/pricing/",
      "final_url": "https://mixpanel.com/pricing/",
      "accessed_on": "2026-12-03",
      "captured_at": "2026-12-03T17:23:52.164776+00:00",
      "page_updated_at": null,
      "original_html_sha256": "5004d395d80e5a663e8f78bf510957c403cf6a8defb134b2e1fe2245a13a857a"
    },
    "extraction": {
      "run_id": "extraction-run-20261203T175819.688128Z",
      "extractor_name": "collector/src/extract_vendor_page_text.py",
      "extractor_version": null,
      "output_filename": "vendor_page_text.jsonl",
      "jsonl_sha256": "d6f0039ebb7c6b45033eefad2760b5e81a82caf319c6b53fa1e6e8dbd58a7aa9"
    },
    "evidence": {
      "evidence_type": "limitation",
      "source_observation": {
        "summary": "The Free plan card lists a limit of up to one million events per month."
      },
      "references": [
        {
          "block_index": 25,
          "block_type": "paragraph",
          "semantic_scope": "main",
          "group_id": "card1",
          "responsive_context": "desktop"
        },
        { "block_index": 1961, "block_type": "list_item", "semantic_scope": "main" }
      ]
    },
    "interpretation": {
      "capability_mapping": {
        "capability_id": "event_analytics",
        "category_id": "core_analytics"
      },
      "relevance": "direct",
      "product_scope": {
        "product_name": "Mixpanel",
        "module_name": null,
        "relationship": "not_stated",
        "source_reference_indexes": [25, 1961]
      },
      "access_conditions": [
        {
          "scope": "Monthly event volume",
          "plan_name": "Free",
          "access_state": "limited",
          "condition": "Up to 1M events per month.",
          "source_reference_indexes": [25, 1961]
        }
      ]
    }
  },
  {
    "schema_version": 1,
    "record_id": "ev-mixpanel-data-pipelines-001",
    "vendor_id": "mixpanel",
    "source": {
      "source_id": "mixpanel_com_pricing-d60b76cc9738",
      "title": "Mixpanel Pricing: Find Your Plan & Get Started | Mixpanel",
      "url": "https://mixpanel.com/pricing/",
      "final_url": "https://mixpanel.com/pricing/",
      "accessed_on": "2026-12-03",
      "captured_at": "2026-12-03T17:23:52.164776+00:00",
      "page_updated_at": null,
      "original_html_sha256": "5004d395d80e5a663e8f78bf510957c403cf6a8defb134b2e1fe2245a13a857a"
    },
    "extraction": {
      "run_id": "extraction-run-20261203T175819.688128Z",
      "extractor_name": "collector/src/extract_vendor_page_text.py",
      "extractor_version": null,
      "output_filename": "vendor_page_text.jsonl",
      "jsonl_sha256": "d6f0039ebb7c6b45033eefad2760b5e81a82caf319c6b53fa1e6e8dbd58a7aa9"
    },
    "evidence": {
      "evidence_type": "dependency",
      "source_observation": {
        "summary": "The pricing matrix describes Data Pipelines as exporting Mixpanel events and user profiles to cloud storage and marks the add-on as unavailable on Free and extra-fee on paid plans."
      },
      "references": [
        { "block_index": 2034, "block_type": "list_item", "semantic_scope": "main" }
      ]
    },
    "interpretation": {
      "capability_mapping": {
        "capability_id": "data_export",
        "category_id": "data_and_integration"
      },
      "relevance": "direct",
      "product_scope": {
        "product_name": "Mixpanel",
        "module_name": "Data Pipelines",
        "relationship": "add_on",
        "source_reference_indexes": [2034]
      },
      "access_conditions": [
        {
          "scope": "Data Pipelines access",
          "plan_name": "Free",
          "access_state": "unavailable",
          "condition": null,
          "source_reference_indexes": [2034]
        },
        {
          "scope": "Data Pipelines access",
          "plan_name": "Growth or Enterprise",
          "access_state": "add_on",
          "condition": "Extra fee stated by the page.",
          "source_reference_indexes": [2034]
        }
      ],
      "dependencies": [
        {
          "name": "Data Pipelines",
          "dependency_type": "add_on",
          "relationship": "mentioned",
          "source_reference_indexes": [2034]
        }
      ]
    }
  },
  {
    "schema_version": 1,
    "record_id": "ev-pendo-guides-001",
    "vendor_id": "pendo",
    "source": {
      "source_id": "support_pendo_io_hc_en-us_articles_20826000368411-Take-a-tour-of-Pendo-2bd9c945455e",
      "title": "Take a tour of Pendo – Pendo Help Center",
      "url": "https://support.pendo.io/hc/en-us/articles/20826000368411-Take-a-tour-of-Pendo",
      "final_url": "https://support.pendo.io/hc/en-us/articles/20826000368411-Take-a-tour-of-Pendo",
      "accessed_on": "2026-12-03",
      "captured_at": "2026-12-03T17:23:53.142049+00:00",
      "page_updated_at": "2026-10-05",
      "original_html_sha256": "e1d644bb0a9c61cd701b7b86139bbc3686329a2c2b8a2fb41f4050545007eb1a"
    },
    "extraction": {
      "run_id": "extraction-run-20261203T175819.688128Z",
      "extractor_name": "collector/src/extract_vendor_page_text.py",
      "extractor_version": null,
      "output_filename": "vendor_page_text.jsonl",
      "jsonl_sha256": "d6f0039ebb7c6b45033eefad2760b5e81a82caf319c6b53fa1e6e8dbd58a7aa9"
    },
    "evidence": {
      "evidence_type": "support",
      "source_observation": {
        "summary": "The article describes Pendo Guides as in-app messages for feature announcements, task walkthroughs, polls and onboarding, and lists guide creation and delivery functions."
      },
      "references": [
        { "block_index": 79, "block_type": "paragraph", "semantic_scope": "article" },
        { "block_index": 80, "block_type": "list_item", "semantic_scope": "article" }
      ]
    },
    "interpretation": {
      "capability_mapping": {
        "capability_id": "in_app_guidance_onboarding",
        "category_id": "engagement"
      },
      "relevance": "direct",
      "product_scope": {
        "product_name": "Pendo",
        "module_name": "Guides",
        "relationship": "module",
        "source_reference_indexes": [79, 80]
      },
      "access_conditions": [
        {
          "scope": "Guides access and plan entitlement",
          "plan_name": null,
          "access_state": "not_stated",
          "condition": null,
          "source_reference_indexes": [79, 80]
        }
      ],
      "open_questions": ["The article does not say which subscriptions or plans include Guides."]
    }
  },
  {
    "schema_version": 1,
    "record_id": "ev-pendo-sentiment-addon-001",
    "vendor_id": "pendo",
    "source": {
      "source_id": "support_pendo_io_hc_en-us_articles_20826000368411-Take-a-tour-of-Pendo-2bd9c945455e",
      "title": "Take a tour of Pendo – Pendo Help Center",
      "url": "https://support.pendo.io/hc/en-us/articles/20826000368411-Take-a-tour-of-Pendo",
      "final_url": "https://support.pendo.io/hc/en-us/articles/20826000368411-Take-a-tour-of-Pendo",
      "accessed_on": "2026-12-03",
      "captured_at": "2026-12-03T17:23:53.142049+00:00",
      "page_updated_at": "2026-10-05",
      "original_html_sha256": "e1d644bb0a9c61cd701b7b86139bbc3686329a2c2b8a2fb41f4050545007eb1a"
    },
    "extraction": {
      "run_id": "extraction-run-20261203T175819.688128Z",
      "extractor_name": "collector/src/extract_vendor_page_text.py",
      "extractor_version": null,
      "output_filename": "vendor_page_text.jsonl",
      "jsonl_sha256": "d6f0039ebb7c6b45033eefad2760b5e81a82caf319c6b53fa1e6e8dbd58a7aa9"
    },
    "evidence": {
      "evidence_type": "dependency",
      "source_observation": {
        "summary": "The page says subscriptions with the Sentiment add-on, then marked beta, show Sentiment instead of NPS and add PMF/CSAT survey tools."
      },
      "references": [
        { "block_index": 75, "block_type": "heading_h3", "semantic_scope": "article" },
        { "block_index": 77, "block_type": "paragraph", "semantic_scope": "article" }
      ]
    },
    "interpretation": {
      "capability_mapping": {
        "capability_id": "surveys_feedback",
        "category_id": "engagement"
      },
      "relevance": "direct",
      "product_scope": {
        "product_name": "Pendo",
        "module_name": "Sentiment",
        "relationship": "add_on",
        "source_reference_indexes": [75, 77]
      },
      "access_conditions": [
        {
          "scope": "PMF and CSAT survey tools",
          "plan_name": null,
          "access_state": "add_on",
          "condition": "Subscription must include the Sentiment add-on; the page describes it as in beta.",
          "source_reference_indexes": [77]
        }
      ],
      "dependencies": [
        {
          "name": "Sentiment add-on",
          "dependency_type": "add_on",
          "relationship": "required",
          "source_reference_indexes": [77]
        }
      ],
      "open_questions": ["The page gives no price or plan eligibility for the add-on."]
    }
  }
]
```

## Capture versioning and review policy

- A changed `source.original_html_sha256` represents a new source capture version, even if the URL is unchanged.
- Do not silently replace old source metadata, extraction artifacts or evidence records. Preserve their hashes and references; create records tied to the new capture and extraction artifact.
- A different extraction run or JSONL hash creates a different block-index namespace. Existing records continue to point to the artifact identified in their `extraction` object.
- No elaborate version-management service is proposed. The source hash, extraction run ID and JSONL hash are sufficient identifiers for this research stage.
- Formal source-quality review and assessment approval are deferred until actual capability assessments are introduced. This proposal adds no approval workflow or numeric confidence score.

## How evidence records contribute to a later assessment

For one vendor/capability pair, a later assessment can gather all linked evidence records and summarize:

- directly described functionality;
- limits, plan/role conditions, add-ons and dependencies;
- product/module boundary and whether that boundary is explicit;
- evidence that is related but insufficient, ambiguous or conflicting;
- source recency and the date of later verification.

For example, an Amplitude view capability could use one record for the all-plans statement and another for Growth/Enterprise and role-limited view editing. The assessment would preserve that nuance and ask about read access on lower plans. A PostHog context record about seeing experiment results would not, by itself, establish A/B testing. Assessment authors should cite record IDs and retain unresolved questions rather than converting silence into a negative finding.

## Design questions left open

- Should `access_state: not_stated` be stored as an explicit scoped row, as in the Amplitude example, or should unknown boundaries live only in `open_questions`? This proposal allows both but recommends the explicit row when a particular operation/plan boundary is under review.
- How should conflicting vendor claims, deprecated pages, and secondary sources be represented? A future model may need a source quality/review field, but this proposal intentionally avoids a numeric confidence score.
- What verification date/expiry policy should apply to later assessments? That is deferred with the assessment workflow.
