---
id: "pred:HAS_VARIANT"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_VARIANT"]
aliases: ["has variant"]
capabilities: ["get","neighbors","propose:edge.structural"]
cardDigest: "sha256:b94cab99199ba5a7986ee281e41ab5f668788d0ee7427054e19f6592a11079a1"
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
