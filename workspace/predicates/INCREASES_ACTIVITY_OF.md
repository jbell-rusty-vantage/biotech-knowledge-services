---
id: "pred:INCREASES_ACTIVITY_OF"
kind: "predicate"
module: "D2"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#INCREASES_ACTIVITY_OF"]
aliases: ["increases activity of"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:fa3c8cd752032599ac558c82472a1a129e2af3fbdb43d09c0a9d8d3064bc5e5d"
---
# Predicate INCREASES_ACTIVITY_OF

| | |
| --- | --- |
| id | `pred:INCREASES_ACTIVITY_OF` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D2](../modules/D2.md) |
| subject types | [ChemicalSubstance](../nodes/ChemicalSubstance.md), [IngredientMaterial](../nodes/IngredientMaterial.md), [Intervention](../nodes/Intervention.md) |
| object types | [Mechanism](../nodes/Mechanism.md), [MolecularEntity](../nodes/MolecularEntity.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-MX-06`, `Q-D2-04`, `Q-D2-05`, `Q-D2-19` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'INCREASES_ACTIVITY_OF'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named INCREASES_ACTIVITY_OF.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#INCREASES_ACTIVITY_OF`
