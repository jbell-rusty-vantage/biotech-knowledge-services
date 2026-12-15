---
id: "pred:FOOD_FROM_TAXON"
kind: "predicate"
module: "D12"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#FOOD_FROM_TAXON"]
aliases: ["food from taxon"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:a9312c0b1b6de99f97f7b3e6cafc41ec10fc783a02f81b6ba1766cc7a2d8a8f6"
---
# Predicate FOOD_FROM_TAXON

| | |
| --- | --- |
| id | `pred:FOOD_FROM_TAXON` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D12](../modules/D12.md) |
| subject types | [FoodItem](../nodes/FoodItem.md) |
| object types | [Taxon](../nodes/Taxon.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D12-34` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'FOOD_FROM_TAXON'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named FOOD_FROM_TAXON.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#FOOD_FROM_TAXON`
