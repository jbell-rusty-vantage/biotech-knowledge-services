---
id: "pred:FOOD_CONTAINS"
kind: "predicate"
module: "D12"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#FOOD_CONTAINS"]
aliases: ["food contains"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:3e6619e954fd7a1b66b2601985cc3deb6b1c746d6324b8daf88a3f1ea3bb335d"
---
# Predicate FOOD_CONTAINS

| | |
| --- | --- |
| id | `pred:FOOD_CONTAINS` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D12](../modules/D12.md) |
| subject types | [FoodItem](../nodes/FoodItem.md) |
| object types | [ChemicalSubstance](../nodes/ChemicalSubstance.md), [Constituent](../nodes/Constituent.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-PF-01`, `Q-D1-02`, `Q-D1-03`, `Q-D1-11`, `Q-D1-12`, `Q-D1-15`, `Q-D1-19`, `Q-D1-24`, `Q-D10-07`, `Q-D12-01`, `Q-D12-02`, `Q-D12-20`, `Q-D12-21`, `Q-D12-24` |

## Typed edge or Assertion only

A typed edge exists: [FOOD_CONTAINS](../relationships/FOOD_CONTAINS.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'FOOD_CONTAINS'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#FOOD_CONTAINS`
