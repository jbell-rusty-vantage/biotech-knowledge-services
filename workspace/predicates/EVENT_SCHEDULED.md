---
id: "pred:EVENT_SCHEDULED"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#EVENT_SCHEDULED"]
aliases: ["event scheduled"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:9ec7e37633452149451166ebc7e2c840ef2da4411dbb3a80519f87a1ef807afa"
---
# Predicate EVENT_SCHEDULED

| | |
| --- | --- |
| id | `pred:EVENT_SCHEDULED` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D13](../modules/D13.md) |
| subject types | [Event](../nodes/Event.md) |
| object types | (none) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-TM-03`, `Q-D13-11` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'EVENT_SCHEDULED'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named EVENT_SCHEDULED.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#EVENT_SCHEDULED`
