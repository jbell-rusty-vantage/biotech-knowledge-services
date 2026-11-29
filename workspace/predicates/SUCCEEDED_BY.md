---
id: "pred:SUCCEEDED_BY"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#SUCCEEDED_BY"]
aliases: ["succeeded by"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:58881f005a6c9a2dda2ea1c34c5192c1cb056fb768449a4e120e82c6da4fb02b"
---
# Predicate SUCCEEDED_BY

| | |
| --- | --- |
| id | `pred:SUCCEEDED_BY` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [MerchantListing](../nodes/MerchantListing.md), [Organization](../nodes/Organization.md), [Package](../nodes/Package.md), [Product](../nodes/Product.md) |
| object types | [MerchantListing](../nodes/MerchantListing.md), [Organization](../nodes/Organization.md), [Package](../nodes/Package.md), [Product](../nodes/Product.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D6-19`, `Q-D7-09` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'SUCCEEDED_BY'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named SUCCEEDED_BY.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#SUCCEEDED_BY`
