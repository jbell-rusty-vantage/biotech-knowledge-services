---
id: "pred:MEDIATES_TARGET"
kind: "predicate"
module: "D2"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#MEDIATES_TARGET"]
aliases: ["mediates target"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:97c6ba0ce7b6dd8334373d6d2c1535243925a38c664dff97fa24a9aaa10d166e"
---
# Predicate MEDIATES_TARGET

| | |
| --- | --- |
| id | `pred:MEDIATES_TARGET` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D2](../modules/D2.md) |
| subject types | [Mechanism](../nodes/Mechanism.md) |
| object types | [Target](../nodes/Target.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D2-10` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'MEDIATES_TARGET'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named MEDIATES_TARGET.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#MEDIATES_TARGET`
