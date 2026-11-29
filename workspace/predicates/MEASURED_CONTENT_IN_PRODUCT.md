---
id: "pred:MEASURED_CONTENT_IN_PRODUCT"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#MEASURED_CONTENT_IN_PRODUCT"]
aliases: ["measured content in product"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:a0d275c6ca524814e6cef75a644aacc66546022c0af8e6106918934874585c23"
---
# Predicate MEASURED_CONTENT_IN_PRODUCT

| | |
| --- | --- |
| id | `pred:MEASURED_CONTENT_IN_PRODUCT` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [Product](../nodes/Product.md), [ProductVariant](../nodes/ProductVariant.md) |
| object types | [ChemicalSubstance](../nodes/ChemicalSubstance.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D1-09` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'MEASURED_CONTENT_IN_PRODUCT'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named MEASURED_CONTENT_IN_PRODUCT.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#MEASURED_CONTENT_IN_PRODUCT`
