---
id: "pred:IMPLEMENTS_PUBLICATION"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#IMPLEMENTS_PUBLICATION"]
aliases: ["implements publication"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:494589458db23a43d55deb59ebbb21b38e30d131eb25aa491357d58b960f8689"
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
