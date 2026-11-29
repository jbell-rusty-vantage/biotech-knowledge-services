---
id: "pred:VALUATION_AMOUNT"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#VALUATION_AMOUNT"]
aliases: ["valuation amount"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:6d1c0ef4920a74b29730be109bbfc7b30421b9c1a1335c1f97542d1107d2d73e"
---
# Predicate VALUATION_AMOUNT

| | |
| --- | --- |
| id | `pred:VALUATION_AMOUNT` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D14](../modules/D14.md) |
| subject types | [Organization](../nodes/Organization.md) |
| object types | (none) |
| literal forms | `valueNumber` (unitCode iso4217:<CODE>) |
| qualifiers | `valuationBasis` · required `valuationBasis` |
| aliases | (none) |
| questions | `Q-D14-07` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueNumber`, unit unitCode iso4217:<CODE>) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#VALUATION_AMOUNT`
