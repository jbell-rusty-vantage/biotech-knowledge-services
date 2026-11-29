---
id: "pred:DECREASES_ACTIVITY_OF"
kind: "predicate"
module: "D2"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#DECREASES_ACTIVITY_OF"]
aliases: ["decreases activity of"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:f3cc5fae052801e4b906967d6b6e4993a78bfc698faaed2f37a2db4c6e998ebc"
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
