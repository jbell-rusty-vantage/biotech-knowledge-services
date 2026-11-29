---
id: "pred:ATTENUATES_INDUCTION_OF"
kind: "predicate"
module: "D2"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#ATTENUATES_INDUCTION_OF"]
aliases: ["attenuates induction of"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:f3a025221070ab6d3b06adea38a4daa6f80054cb6c0b2f5ba875f26876aede27"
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
