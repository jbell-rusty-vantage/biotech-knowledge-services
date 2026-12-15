---
id: "pred:DECREASES_ACTIVITY_OF"
kind: "predicate"
module: "D2"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#DECREASES_ACTIVITY_OF"]
aliases: ["decreases activity of"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:ee1649ea7884b762fd08854e20e7121b1ce74a21323e86f6b235c6a3f9bffd03"
---
# Predicate DECREASES_ACTIVITY_OF

| | |
| --- | --- |
| id | `pred:DECREASES_ACTIVITY_OF` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D2](../modules/D2.md) |
| subject types | [ChemicalSubstance](../nodes/ChemicalSubstance.md), [IngredientMaterial](../nodes/IngredientMaterial.md), [Intervention](../nodes/Intervention.md) |
| object types | [Mechanism](../nodes/Mechanism.md), [MolecularEntity](../nodes/MolecularEntity.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-MX-06`, `Q-D2-05`, `Q-D2-09`, `Q-D2-19`, `Q-D2-25` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'DECREASES_ACTIVITY_OF'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named DECREASES_ACTIVITY_OF.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#DECREASES_ACTIVITY_OF`
