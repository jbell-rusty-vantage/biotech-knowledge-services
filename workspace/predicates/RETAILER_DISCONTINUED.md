---
id: "pred:RETAILER_DISCONTINUED"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#RETAILER_DISCONTINUED"]
aliases: ["retailer discontinued"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:6d73d4ada2d4263d88cb37c622ee520c31e25e5be2bf4dbab4616ae1d53dffd9"
---
# Predicate RETAILER_DISCONTINUED

| | |
| --- | --- |
| id | `pred:RETAILER_DISCONTINUED` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [MerchantListing](../nodes/MerchantListing.md) |
| object types | (none) |
| literal forms | `valueBoolean` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-CM-05`, `Q-D6-19` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueBoolean`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#RETAILER_DISCONTINUED`
