---
id: "pred:OUTCOME_MEASURED_WITH"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#OUTCOME_MEASURED_WITH"]
aliases: ["outcome measured with"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:5823c2ba5aac5dcd76dcaa579e6891f7d418c6ec0a0f4efbcbfa3b01e70922fe"
---
# Predicate OUTCOME_MEASURED_WITH

| | |
| --- | --- |
| id | `pred:OUTCOME_MEASURED_WITH` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [OutcomeDefinition](../nodes/OutcomeDefinition.md) |
| object types | [AlgorithmVersion](../nodes/AlgorithmVersion.md), [AssayVersion](../nodes/AssayVersion.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D4-02`, `Q-D4-14` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'OUTCOME_MEASURED_WITH'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named OUTCOME_MEASURED_WITH.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#OUTCOME_MEASURED_WITH`
