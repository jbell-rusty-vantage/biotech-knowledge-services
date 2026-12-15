---
id: "pred:SUCCEEDED_BY"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#SUCCEEDED_BY"]
aliases: ["succeeded by"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:1ba1a887e629613aec91e5e39ea9c5e56c5c64436aa6207f7753879ba660a12c"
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
