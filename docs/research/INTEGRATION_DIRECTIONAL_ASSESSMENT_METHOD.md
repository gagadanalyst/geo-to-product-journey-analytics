# Inbound and outbound assessment method

This method adds directional detail to four existing capabilities: `apis`, `data_export`, `data_warehouse_integration`, and `third_party_data_integration`. It preserves the 15-capability catalogue and each capability's existing overall `status` for compatibility.

## Direction fields

Each of the four capabilities has a `directional_assessments` object with `inbound` and `outbound` entries. Each entry contains:

- `applicability`: `applicable` or `not_applicable`;
- `status`: `Full`, `Partial`, `None`, `Unknown`, or `Not Applicable`;
- `evidence_record_ids`: evidence records mapped to the same vendor and capability;
- `note`: the supported flow, limitation, or specific evidence gap.

Inbound means external data flows into the assessed product. Outbound means product data flows to an external system. Do not infer one direction from evidence for the other. `data_export` is outbound-only: its inbound entry is `applicability: not_applicable`, `status: Not Applicable`, and an empty evidence list. Not Applicable is excluded from roll-up decisions.

Use the existing status meanings independently for each applicable direction. Unknown must state what the available evidence does not establish; it is neither None nor positive support. Plan requirements, add-ons, beta labels, partner products, and separate products belong in notes or existing availability fields, not in status values.

## Overall status compatibility rule

When all applicable directions are established, one applicable direction determines the overall status; two Full directions yield Full; two None directions yield None; and a mix of supported and unsupported directions, or any Partial direction, yields Partial.

If an applicable direction remains Unknown, retain the existing overall status unless new evidence independently justifies changing it. Keep the Unknown direction visible, and do not count it as a failure or silently treat it as Full. A known Partial or None direction must remain visible even when another direction is Unknown and the compatibility status is retained.

## Comparison interface

The repository currently contains no comparison-page or website source files. Defer expandable inbound/outbound UI details until a comparison interface exists; do not change or expand the existing 15-capability catalogue.
