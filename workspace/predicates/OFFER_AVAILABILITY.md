---
id: "pred:OFFER_AVAILABILITY"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#OFFER_AVAILABILITY"]
aliases: ["offer availability"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:c8fd95b6e63cd87f77cbad1083e7ce73b68c4a2d7e1286f83cf844d3e891689b"
---
# Predicate OFFER_AVAILABILITY

| | |
| --- | --- |
| id | `pred:OFFER_AVAILABILITY` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [Offer](../nodes/Offer.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-CM-03`, `CQ-CM-05` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#OFFER_AVAILABILITY`
