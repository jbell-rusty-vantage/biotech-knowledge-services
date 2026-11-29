---
id: "pred:OFFER_PRICE_TRACKER_LOW"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#OFFER_PRICE_TRACKER_LOW"]
aliases: ["offer price tracker low"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:570ced111d0ed2252116c1145c51a66c6b9d6f3f1888bc45d90273709bfff975"
---
# Predicate OFFER_PRICE_TRACKER_LOW

| | |
| --- | --- |
| id | `pred:OFFER_PRICE_TRACKER_LOW` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [MerchantListing](../nodes/MerchantListing.md), [Offer](../nodes/Offer.md) |
| object types | (none) |
| literal forms | `valueNumber` (unitCode = iso4217:<CODE>) |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueNumber`, unit unitCode = iso4217:<CODE>) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#OFFER_PRICE_TRACKER_LOW`
