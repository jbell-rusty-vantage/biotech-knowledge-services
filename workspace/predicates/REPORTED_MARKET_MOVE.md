---
id: "pred:REPORTED_MARKET_MOVE"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#REPORTED_MARKET_MOVE"]
aliases: ["reported market move"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:2b314a72926e642896521e13bd792e840ef31a8eb4ba21d0a83ce153869160b8"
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
