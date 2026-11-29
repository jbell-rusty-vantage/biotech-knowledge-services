---
id: "pred:MARKED_WITH_PATENT"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#MARKED_WITH_PATENT"]
aliases: ["marked with patent"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:30c39de0862a50bc22fb2b388ede74d6774fc0a07e88ebe4ca3aa746e6c1a29c"
---
# Predicate MARKED_WITH_PATENT

| | |
| --- | --- |
| id | `pred:MARKED_WITH_PATENT` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [Product](../nodes/Product.md) |
| object types | [Patent](../nodes/Patent.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D8-14` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'MARKED_WITH_PATENT'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named MARKED_WITH_PATENT.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#MARKED_WITH_PATENT`
