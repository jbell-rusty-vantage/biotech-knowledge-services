---
id: "pred:CONTINGENT_ON"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#CONTINGENT_ON"]
aliases: ["contingent on"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:9ade1c074d273cfe6d4b6ea2173eaf2f0e6e619941d7483f975fbeda28862cde"
---
# Predicate CONTINGENT_ON

| | |
| --- | --- |
| id | `pred:CONTINGENT_ON` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D13](../modules/D13.md) |
| subject types | [Event](../nodes/Event.md) |
| object types | [Study](../nodes/Study.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D13-12` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'CONTINGENT_ON'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named CONTINGENT_ON.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#CONTINGENT_ON`
