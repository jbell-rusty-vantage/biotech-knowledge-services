---
id: "pred:EVENT_OCCURRED"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#EVENT_OCCURRED"]
aliases: ["event occurred"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:ea1f092b23ea8de2f50aeaf2224b56c4cad7f5cf85abca187e70236a66f63aca"
---
# Predicate EVENT_OCCURRED

| | |
| --- | --- |
| id | `pred:EVENT_OCCURRED` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D13](../modules/D13.md) |
| subject types | [Event](../nodes/Event.md) |
| object types | (none) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-EV-05`, `CQ-TM-01`, `CQ-TM-03`, `Q-D13-11`, `Q-D13-22` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'EVENT_OCCURRED'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named EVENT_OCCURRED.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#EVENT_OCCURRED`
