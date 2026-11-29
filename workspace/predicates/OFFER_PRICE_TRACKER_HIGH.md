---
id: "pred:OFFER_PRICE_TRACKER_HIGH"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#OFFER_PRICE_TRACKER_HIGH"]
aliases: ["offer price tracker high"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:d515fcf7c79ead78c0c09ead9b048ad1ed810f5780a910351e3cff0dd3144723"
---
# Predicate OFFER_PRICE_TRACKER_HIGH

| | |
| --- | --- |
| id | `pred:OFFER_PRICE_TRACKER_HIGH` |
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

- `release:vocabularies/predicates.yaml#OFFER_PRICE_TRACKER_HIGH`
