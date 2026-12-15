---
id: "pred:REPUBLISHES"
kind: "predicate"
module: "D9"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#REPUBLISHES"]
aliases: ["republishes"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:cf98b5d406d08bcdd518fdaf05585372c1d0d3da596526f8403e4a215065b1a7"
---
# Predicate REPUBLISHES

| | |
| --- | --- |
| id | `pred:REPUBLISHES` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D9](../modules/D9.md) |
| subject types | [MediaWork](../nodes/MediaWork.md) |
| object types | [MediaWork](../nodes/MediaWork.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-CL-06`, `Q-D9-07` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'REPUBLISHES'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named REPUBLISHES.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#REPUBLISHES`
