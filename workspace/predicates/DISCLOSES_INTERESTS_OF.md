---
id: "pred:DISCLOSES_INTERESTS_OF"
kind: "predicate"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#DISCLOSES_INTERESTS_OF"]
aliases: ["discloses interests of"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:0cfd2de4089adb6abbe4fdb792fac581f74209a5ef54c572839999bb48a5e002"
---
# Predicate DISCLOSES_INTERESTS_OF

| | |
| --- | --- |
| id | `pred:DISCLOSES_INTERESTS_OF` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [K](../modules/K.md) |
| subject types | [Source](../nodes/Source.md) |
| object types | [Person](../nodes/Person.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D7-20` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'DISCLOSES_INTERESTS_OF'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named DISCLOSES_INTERESTS_OF.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#DISCLOSES_INTERESTS_OF`
