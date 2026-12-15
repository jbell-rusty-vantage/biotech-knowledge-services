---
id: "pred:VARIANT_OF"
kind: "predicate"
module: "D12"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#VARIANT_OF"]
aliases: ["variant of"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:ed32f5d6b47a293d2580a55e23b8fee8da55b865168fa00805fb16b011e9e31c"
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
