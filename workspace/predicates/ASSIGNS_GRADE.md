---
id: "pred:ASSIGNS_GRADE"
kind: "predicate"
module: "D10"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#ASSIGNS_GRADE"]
aliases: ["assigns grade"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:112e1764867f19db410429729c6aa55f119097c1f8889a081fda14737a7c3947"
---
# Predicate ASSIGNS_GRADE

| | |
| --- | --- |
| id | `pred:ASSIGNS_GRADE` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D10](../modules/D10.md) |
| subject types | (none) |
| object types | (none) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-AX-24`, `Q-D10-07` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'ASSIGNS_GRADE'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named ASSIGNS_GRADE.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#ASSIGNS_GRADE`
