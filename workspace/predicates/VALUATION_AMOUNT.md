---
id: "pred:VALUATION_AMOUNT"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#VALUATION_AMOUNT"]
aliases: ["valuation amount"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:78c3dd7b86706bf4e9e67ad0ae0cbfbb23e0ad019544d6afb8a790ac57a3e154"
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
