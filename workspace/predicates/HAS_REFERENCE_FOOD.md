---
id: "pred:HAS_REFERENCE_FOOD"
kind: "predicate"
module: "D12"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_REFERENCE_FOOD"]
aliases: ["has reference food"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:c69f45ac85834e59d2eed6015d1d7768f6d964b142f61adb87b341f881233c54"
---
# Predicate HAS_REFERENCE_FOOD

| | |
| --- | --- |
| id | `pred:HAS_REFERENCE_FOOD` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D12](../modules/D12.md) |
| subject types | [Product](../nodes/Product.md) |
| object types | [FoodItem](../nodes/FoodItem.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D12-03`, `Q-D12-04`, `Q-D12-05`, `Q-D12-30`, `Q-D12-34` |

## Typed edge or Assertion only

A typed edge exists: [HAS_REFERENCE_FOOD](../relationships/HAS_REFERENCE_FOOD.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'HAS_REFERENCE_FOOD'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#HAS_REFERENCE_FOOD`
