---
id: "pred:IMPLEMENTS_MODEL"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#IMPLEMENTS_MODEL"]
aliases: ["implements model"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:4382b3123032e128d92e318ac3424c273bb9c583c4fff9dcc7ee9f78c98e6a8c"
---
# Predicate IMPLEMENTS_MODEL

| | |
| --- | --- |
| id | `pred:IMPLEMENTS_MODEL` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D14](../modules/D14.md) |
| subject types | [AlgorithmVersion](../nodes/AlgorithmVersion.md), [Device](../nodes/Device.md) |
| object types | [ModelVersion](../nodes/ModelVersion.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D14-11` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'IMPLEMENTS_MODEL'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named IMPLEMENTS_MODEL.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#IMPLEMENTS_MODEL`
