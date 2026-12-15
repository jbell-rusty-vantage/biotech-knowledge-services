---
id: "pred:MATERIAL_CONTAINS"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#MATERIAL_CONTAINS"]
aliases: ["material contains"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:51b9e7fc4ff73c98088b53165e96ed8c5f975f7a260593d15ca08545e789c250"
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
