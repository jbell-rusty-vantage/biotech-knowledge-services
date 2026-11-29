---
id: "pred:ADMINISTERS"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#ADMINISTERS"]
aliases: ["administers"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:4120a8e64c70d5d120d1968512e9a8df26c09ecc77f824ec5871a7b72f107c83"
---
# Predicate ADMINISTERS

| | |
| --- | --- |
| id | `pred:ADMINISTERS` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [InterventionComponent](../nodes/InterventionComponent.md) |
| object types | [DietaryPattern](../nodes/DietaryPattern.md), [FoodItem](../nodes/FoodItem.md), [IngredientMaterial](../nodes/IngredientMaterial.md), [Intervention](../nodes/Intervention.md), [ProductVariant](../nodes/ProductVariant.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-ST-01`, `CQ-ST-02`, `Q-D11-03`, `Q-D3-04`, `Q-D3-05`, `Q-D3-06` |

## Typed edge or Assertion only

A typed edge exists: [ADMINISTERS](../relationships/ADMINISTERS.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'ADMINISTERS'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#ADMINISTERS`
