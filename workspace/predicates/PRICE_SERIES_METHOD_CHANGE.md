---
id: "pred:PRICE_SERIES_METHOD_CHANGE"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#PRICE_SERIES_METHOD_CHANGE"]
aliases: ["price series method change"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:8c48835ee2703afd339770b5cc2367bbb19f85c27dbbc0004f7bc31210f3c6f2"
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
