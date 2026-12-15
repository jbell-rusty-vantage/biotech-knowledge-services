---
id: "pred:HAS_VARIANT"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_VARIANT"]
aliases: ["has variant"]
capabilities: ["get","neighbors","propose:edge.structural"]
cardDigest: "sha256:970a4d6cca60d1cc1f2209e14da20912e49fdc64453f8a1f5f7ecab95f2ff0dc"
---
# Predicate HAS_VARIANT

| | |
| --- | --- |
| id | `pred:HAS_VARIANT` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [Product](../nodes/Product.md) |
| object types | [ProductVariant](../nodes/ProductVariant.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-AX-25`, `CQ-RC-06`, `Q-D5-01`, `Q-D5-04`, `Q-D5-06`, `Q-D5-08`, `Q-D5-13`, `Q-D5-14`, `Q-D5-20`, `Q-D5-22`, `Q-D5-23`, `Q-D6-02`, `Q-D6-16` |

## Typed edge or Assertion only

A typed edge exists: [HAS_VARIANT](../relationships/HAS_VARIANT.md) (structural). Each stored edge is authorized by one Assertion with `predicate: 'HAS_VARIANT'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.structural`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#HAS_VARIANT`
