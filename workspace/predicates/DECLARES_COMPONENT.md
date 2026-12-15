---
id: "pred:DECLARES_COMPONENT"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#DECLARES_COMPONENT"]
aliases: ["declares component"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:44b7f88da7d94c2184bb37d8c86447ce11f9fb45ee3f1e346de72223eb877c98"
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
