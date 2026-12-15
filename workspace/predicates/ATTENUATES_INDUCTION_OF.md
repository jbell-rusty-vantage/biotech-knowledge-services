---
id: "pred:ATTENUATES_INDUCTION_OF"
kind: "predicate"
module: "D2"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#ATTENUATES_INDUCTION_OF"]
aliases: ["attenuates induction of"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:b30d965a1b7223aaa8f0ea8eefdb81cb2147e221d7258eeeb738e01d12a2ff05"
---
# Predicate ATTENUATES_INDUCTION_OF

| | |
| --- | --- |
| id | `pred:ATTENUATES_INDUCTION_OF` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D2](../modules/D2.md) |
| subject types | [ChemicalSubstance](../nodes/ChemicalSubstance.md), [Intervention](../nodes/Intervention.md) |
| object types | [Mechanism](../nodes/Mechanism.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D2-09` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'ATTENUATES_INDUCTION_OF'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named ATTENUATES_INDUCTION_OF.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#ATTENUATES_INDUCTION_OF`
