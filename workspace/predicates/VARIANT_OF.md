---
id: "pred:VARIANT_OF"
kind: "predicate"
module: "D12"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#VARIANT_OF"]
aliases: ["variant of"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:8c601410af89be5d61bb438e8395b1278142af9c52dc892d4f9cd42b33a3e53f"
---
# Predicate VARIANT_OF

| | |
| --- | --- |
| id | `pred:VARIANT_OF` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D12](../modules/D12.md) |
| subject types | [FoodItem](../nodes/FoodItem.md) |
| object types | [FoodItem](../nodes/FoodItem.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D12-02` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'VARIANT_OF'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named VARIANT_OF.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#VARIANT_OF`
