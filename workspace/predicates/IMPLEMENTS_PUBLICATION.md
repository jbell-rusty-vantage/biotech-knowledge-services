---
id: "pred:IMPLEMENTS_PUBLICATION"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#IMPLEMENTS_PUBLICATION"]
aliases: ["implements publication"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:592bfe9b048b0d869d39edcd9800ebf27e09caf89209bbeb034ba8dfbf92eeab"
---
# Predicate IMPLEMENTS_PUBLICATION

| | |
| --- | --- |
| id | `pred:IMPLEMENTS_PUBLICATION` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D4](../modules/D4.md) |
| subject types | [AlgorithmVersion](../nodes/AlgorithmVersion.md) |
| object types | [Source](../nodes/Source.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D4-06`, `Q-D4-20` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'IMPLEMENTS_PUBLICATION'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named IMPLEMENTS_PUBLICATION.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#IMPLEMENTS_PUBLICATION`
