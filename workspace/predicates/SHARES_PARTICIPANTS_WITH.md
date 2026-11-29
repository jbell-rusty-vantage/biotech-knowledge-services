---
id: "pred:SHARES_PARTICIPANTS_WITH"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#SHARES_PARTICIPANTS_WITH"]
aliases: ["shares participants with"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:1de2ccb672cd05221f34c8fc067051406c0d4323b0308fea99c1f73691f417fb"
---
# Predicate SHARES_PARTICIPANTS_WITH

| | |
| --- | --- |
| id | `pred:SHARES_PARTICIPANTS_WITH` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [Study](../nodes/Study.md) |
| object types | [Study](../nodes/Study.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-ST-07` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'SHARES_PARTICIPANTS_WITH'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named SHARES_PARTICIPANTS_WITH.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#SHARES_PARTICIPANTS_WITH`
