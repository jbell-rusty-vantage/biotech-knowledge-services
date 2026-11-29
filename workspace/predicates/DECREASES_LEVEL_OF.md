---
id: "pred:DECREASES_LEVEL_OF"
kind: "predicate"
module: "D2"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#DECREASES_LEVEL_OF"]
aliases: ["decreases level of"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:6c9b56674732efd343b206d02844629506f9b29968addad64a694e9e905fe10a"
---
# Predicate DECREASES_LEVEL_OF

| | |
| --- | --- |
| id | `pred:DECREASES_LEVEL_OF` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D2](../modules/D2.md) |
| subject types | [Mechanism](../nodes/Mechanism.md), [MolecularEntity](../nodes/MolecularEntity.md) |
| object types | [Biomarker](../nodes/Biomarker.md), [ChemicalSubstance](../nodes/ChemicalSubstance.md), [MolecularEntity](../nodes/MolecularEntity.md), [Outcome](../nodes/Outcome.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-MX-06`, `Q-D2-05`, `Q-D2-09`, `Q-D2-14`, `Q-D2-22`, `Q-D2-25`, `Q-D2-26` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'DECREASES_LEVEL_OF'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named DECREASES_LEVEL_OF.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#DECREASES_LEVEL_OF`
