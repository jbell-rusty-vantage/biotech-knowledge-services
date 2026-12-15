---
id: "pred:OUTCOME_MEASURED_WITH"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#OUTCOME_MEASURED_WITH"]
aliases: ["outcome measured with"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:6dfb6d4ac2d672f3b7d1cde6a2bd122041b6bf5350b84ed618c4683bcc34f860"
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
