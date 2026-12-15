---
id: "pred:OFFER_PRICE_BUNDLE"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#OFFER_PRICE_BUNDLE"]
aliases: ["offer price bundle"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:bfac82173b976128f0c57b8c3438e3054dcebb6d14edf015585d4420e27fae49"
---
# Predicate OFFER_PRICE_BUNDLE

| | |
| --- | --- |
| id | `pred:OFFER_PRICE_BUNDLE` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | (none) |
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

- `release:vocabularies/predicates.yaml#OFFER_PRICE_BUNDLE`
