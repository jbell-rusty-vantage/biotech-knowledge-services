---
id: "pred:HAS_DATA_QUALITY_WARNING"
kind: "predicate"
module: "D12"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_DATA_QUALITY_WARNING"]
aliases: ["has data quality warning"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:1836c419c87c5da5d89df3e9565def3923b25ebd68cface1fbd0bb06b7cd278d"
---
# Predicate HAS_DATA_QUALITY_WARNING

| | |
| --- | --- |
| id | `pred:HAS_DATA_QUALITY_WARNING` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D12](../modules/D12.md) |
| subject types | [FoodItem](../nodes/FoodItem.md), [Product](../nodes/Product.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D12-24` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#HAS_DATA_QUALITY_WARNING`
