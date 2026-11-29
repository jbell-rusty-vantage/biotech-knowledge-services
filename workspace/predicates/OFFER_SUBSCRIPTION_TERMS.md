---
id: "pred:OFFER_SUBSCRIPTION_TERMS"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#OFFER_SUBSCRIPTION_TERMS"]
aliases: ["offer subscription terms"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:4bfa3738c02ead60a356a29dcb33865e2e0c5eb7a8ae6a78c95c5c80b4a416f1"
---
# Predicate OFFER_SUBSCRIPTION_TERMS

| | |
| --- | --- |
| id | `pred:OFFER_SUBSCRIPTION_TERMS` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [Offer](../nodes/Offer.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D6-17` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#OFFER_SUBSCRIPTION_TERMS`
