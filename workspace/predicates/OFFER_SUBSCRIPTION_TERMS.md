---
id: "pred:OFFER_SUBSCRIPTION_TERMS"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#OFFER_SUBSCRIPTION_TERMS"]
aliases: ["offer subscription terms"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:e774e8eaf7525fde1c3e4400a1ae36f8d11a33538694ba96f88a06c1682d8023"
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
