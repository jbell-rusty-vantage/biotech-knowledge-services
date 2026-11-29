---
id: "pred:DECLARES_COMPONENT"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#DECLARES_COMPONENT"]
aliases: ["declares component"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:d9f305ac498d59e78de7c2026163dbb39d0d993b45aedcdff90ba8f5e5e2b2d7"
---
# Predicate DECLARES_COMPONENT

| | |
| --- | --- |
| id | `pred:DECLARES_COMPONENT` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [LabelVersion](../nodes/LabelVersion.md) |
| object types | [Constituent](../nodes/Constituent.md), [FoodItem](../nodes/FoodItem.md), [IngredientMaterial](../nodes/IngredientMaterial.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-AX-25`, `CQ-PF-01`, `CQ-PV-04`, `CQ-ST-02`, `Q-D1-19`, `Q-D10-07`, `Q-D6-02`, `Q-D6-08`, `Q-D6-09`, `Q-D6-11`, `Q-D6-12`, `Q-D6-21` |

## Typed edge or Assertion only

A typed edge exists: [DECLARES_COMPONENT](../relationships/DECLARES_COMPONENT.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'DECLARES_COMPONENT'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#DECLARES_COMPONENT`
