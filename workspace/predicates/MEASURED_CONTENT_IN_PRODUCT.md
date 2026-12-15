---
id: "pred:MEASURED_CONTENT_IN_PRODUCT"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#MEASURED_CONTENT_IN_PRODUCT"]
aliases: ["measured content in product"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:24f6c430d6ade3438400a23226f9c90c60525f7cba0427d9d3f2c80b1c022c9d"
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
