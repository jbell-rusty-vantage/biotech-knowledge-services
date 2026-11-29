---
id: "pred:MATERIAL_CONTAINS"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#MATERIAL_CONTAINS"]
aliases: ["material contains"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:adde26eb554cf0f2124a27aea6394aa528ebaaef23de780faf485cdfd73a37ab"
---
# Predicate MATERIAL_CONTAINS

| | |
| --- | --- |
| id | `pred:MATERIAL_CONTAINS` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D1](../modules/D1.md) |
| subject types | [IngredientMaterial](../nodes/IngredientMaterial.md) |
| object types | [ChemicalSubstance](../nodes/ChemicalSubstance.md), [Constituent](../nodes/Constituent.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-ID-03`, `Q-D1-11`, `Q-D1-13`, `Q-D10-07` |

## Typed edge or Assertion only

A typed edge exists: [MATERIAL_CONTAINS](../relationships/MATERIAL_CONTAINS.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'MATERIAL_CONTAINS'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#MATERIAL_CONTAINS`
