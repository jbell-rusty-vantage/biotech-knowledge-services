---
id: "pred:OFFER_PRICE_BUNDLE"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#OFFER_PRICE_BUNDLE"]
aliases: ["offer price bundle"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:273886e0b287baa7c15bfdcd93a93c631af63a591ba036355271776e10bb99a4"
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
