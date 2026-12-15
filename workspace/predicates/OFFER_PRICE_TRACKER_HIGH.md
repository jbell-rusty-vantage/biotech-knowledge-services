---
id: "pred:OFFER_PRICE_TRACKER_HIGH"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#OFFER_PRICE_TRACKER_HIGH"]
aliases: ["offer price tracker high"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:c7c379ba186f539514f926d7410a2800ebdbfcee4a5068bcd6eb305e65a65798"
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
