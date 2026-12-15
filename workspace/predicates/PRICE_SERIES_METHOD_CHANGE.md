---
id: "pred:PRICE_SERIES_METHOD_CHANGE"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#PRICE_SERIES_METHOD_CHANGE"]
aliases: ["price series method change"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:754016309d311da7a9bfc26dc8cf0044fdb408a0391926737eca7b8126a6e38c"
---
# Predicate PRICE_SERIES_METHOD_CHANGE

| | |
| --- | --- |
| id | `pred:PRICE_SERIES_METHOD_CHANGE` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [MerchantListing](../nodes/MerchantListing.md), [Offer](../nodes/Offer.md), [Package](../nodes/Package.md), [Product](../nodes/Product.md), [ProductVariant](../nodes/ProductVariant.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D6-13` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#PRICE_SERIES_METHOD_CHANGE`
