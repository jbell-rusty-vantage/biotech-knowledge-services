---
id: "pred:HAS_GLYCEMIC_INDEX"
kind: "predicate"
module: "D12"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_GLYCEMIC_INDEX"]
aliases: ["has glycemic index"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:66825997c2494f9fbff6d55ae544fb2672500945be3c51d3626c38c9cc88d277"
---
# Predicate HAS_GLYCEMIC_INDEX

| | |
| --- | --- |
| id | `pred:HAS_GLYCEMIC_INDEX` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D12](../modules/D12.md) |
| subject types | [FoodItem](../nodes/FoodItem.md) |
| object types | (none) |
| literal forms | `valueNumber` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D12-08` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueNumber`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#HAS_GLYCEMIC_INDEX`
