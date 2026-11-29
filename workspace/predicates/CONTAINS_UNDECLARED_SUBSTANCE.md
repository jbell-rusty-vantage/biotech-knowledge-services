---
id: "pred:CONTAINS_UNDECLARED_SUBSTANCE"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#CONTAINS_UNDECLARED_SUBSTANCE"]
aliases: ["contains undeclared substance"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:af0f38080b9b450c577663d56733f8e629a34685edac8b661a6c2b5e143c2067"
---
# Predicate CONTAINS_UNDECLARED_SUBSTANCE

| | |
| --- | --- |
| id | `pred:CONTAINS_UNDECLARED_SUBSTANCE` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [Product](../nodes/Product.md), [ProductVariant](../nodes/ProductVariant.md) |
| object types | [ChemicalSubstance](../nodes/ChemicalSubstance.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D1-10` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'CONTAINS_UNDECLARED_SUBSTANCE'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named CONTAINS_UNDECLARED_SUBSTANCE.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#CONTAINS_UNDECLARED_SUBSTANCE`
