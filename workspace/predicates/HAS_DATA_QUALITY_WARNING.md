---
id: "pred:HAS_DATA_QUALITY_WARNING"
kind: "predicate"
module: "D12"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_DATA_QUALITY_WARNING"]
aliases: ["has data quality warning"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:8cdf7639b769436e01cadfca6d2b3bad937562ce93f609a526ca8fb141873cc7"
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
