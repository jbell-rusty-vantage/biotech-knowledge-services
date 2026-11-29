---
id: "pred:ACTIVATES"
kind: "predicate"
module: "D2"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#ACTIVATES"]
aliases: ["activates","DIRECTLY_ACTIVATES","directly activates"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:c86e238aab39ecd0f441a4e183500c7f902c0e5e708842c3edf436a14a0e8720"
---
# Predicate ACTIVATES

| | |
| --- | --- |
| id | `pred:ACTIVATES` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D2](../modules/D2.md) |
| subject types | [ChemicalSubstance](../nodes/ChemicalSubstance.md) |
| object types | [MolecularEntity](../nodes/MolecularEntity.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | [DIRECTLY_ACTIVATES](DIRECTLY_ACTIVATES.md) |
| questions | `Q-D2-08`, `Q-D2-19` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'ACTIVATES'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named ACTIVATES.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#ACTIVATES`
