---
id: "pred:SOLD_THROUGH_CHANNEL"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#SOLD_THROUGH_CHANNEL"]
aliases: ["sold through channel"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:8307f4fc53f0e6281e2b21a7d65eb15aab30346e5d63cb67f86714722e25665c"
---
# Predicate SOLD_THROUGH_CHANNEL

| | |
| --- | --- |
| id | `pred:SOLD_THROUGH_CHANNEL` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [Organization](../nodes/Organization.md), [Product](../nodes/Product.md) |
| object types | [Organization](../nodes/Organization.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D6-04`, `Q-D6-16`, `Q-D6-20` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'SOLD_THROUGH_CHANNEL'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named SOLD_THROUGH_CHANNEL.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#SOLD_THROUGH_CHANNEL`
