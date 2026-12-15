---
id: "pred:OFFER_PRICE_PER_UNIT"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#OFFER_PRICE_PER_UNIT"]
aliases: ["offer price per unit"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:04ed79c9f65640264ceb42716166cbf0b71870e115e541c8f42d9aee1b604412"
---
# Predicate OFFER_PRICE_PER_UNIT

| | |
| --- | --- |
| id | `pred:OFFER_PRICE_PER_UNIT` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [Offer](../nodes/Offer.md) |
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

- `release:vocabularies/predicates.yaml#OFFER_PRICE_PER_UNIT`
