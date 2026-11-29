---
id: "pred:REPORTED_MARKET_MOVE"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#REPORTED_MARKET_MOVE"]
aliases: ["reported market move"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:fe515864ef6eafe32e0403c6b95293a9991068240f94306740a287e9220a82da"
---
# Predicate REPORTED_MARKET_MOVE

| | |
| --- | --- |
| id | `pred:REPORTED_MARKET_MOVE` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D13](../modules/D13.md) |
| subject types | [Event](../nodes/Event.md) |
| object types | [Organization](../nodes/Organization.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D13-14`, `Q-D13-21` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'REPORTED_MARKET_MOVE'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named REPORTED_MARKET_MOVE.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#REPORTED_MARKET_MOVE`
