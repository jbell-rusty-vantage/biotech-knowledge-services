---
id: "pred:OFFER_AVAILABILITY"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#OFFER_AVAILABILITY"]
aliases: ["offer availability"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:ec811f61fc004659e2f8f5e348728b072ac89e795bdb8b84f1a02ca56911b2fa"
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
