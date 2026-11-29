---
id: "pred:FOOD_FROM_TAXON"
kind: "predicate"
module: "D12"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#FOOD_FROM_TAXON"]
aliases: ["food from taxon"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:5833f7e46d7bddab82b330a5f59ab11811705a91130d62510c668a0710bee48b"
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
