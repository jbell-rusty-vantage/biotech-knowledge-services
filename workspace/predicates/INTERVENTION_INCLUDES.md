---
id: "pred:INTERVENTION_INCLUDES"
kind: "predicate"
module: "D5"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#INTERVENTION_INCLUDES"]
aliases: ["intervention includes"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:e750705fc04836b7f1ac6f5f6379f41a140abe4199d0b1e4dfc81c6014944c19"
---
# Predicate INTERVENTION_INCLUDES

| | |
| --- | --- |
| id | `pred:INTERVENTION_INCLUDES` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D5](../modules/D5.md) |
| subject types | [Intervention](../nodes/Intervention.md) |
| object types | [Intervention](../nodes/Intervention.md) |
| literal forms | (none) |
| qualifiers | `dose`, `role` |
| aliases | (none) |
| questions | `Q-D5-25`, `Q-D5-28` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'INTERVENTION_INCLUDES'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named INTERVENTION_INCLUDES.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#INTERVENTION_INCLUDES`
