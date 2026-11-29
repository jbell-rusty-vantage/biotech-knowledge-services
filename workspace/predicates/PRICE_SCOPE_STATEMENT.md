---
id: "pred:PRICE_SCOPE_STATEMENT"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#PRICE_SCOPE_STATEMENT"]
aliases: ["price scope statement"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:9b341548f12e668943864ba8405f490fcc6a0af8005c697db1b566765cc52d49"
---
# Predicate PRICE_SCOPE_STATEMENT

| | |
| --- | --- |
| id | `pred:PRICE_SCOPE_STATEMENT` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [MerchantListing](../nodes/MerchantListing.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#PRICE_SCOPE_STATEMENT`
