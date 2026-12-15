---
id: "pred:FINANCING_AMOUNT"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#FINANCING_AMOUNT"]
aliases: ["financing amount","FINANCING_AMOUNT_SOLD","financing amount sold"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:786e802c688235ffae380c195a0ad0f577cd58d7ad3a07fe2c15f7dea9e5a09b"
---
# Predicate FINANCING_AMOUNT

| | |
| --- | --- |
| id | `pred:FINANCING_AMOUNT` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D13](../modules/D13.md) |
| subject types | [Event](../nodes/Event.md) |
| object types | (none) |
| literal forms | `valueNumber` (unitCode iso4217:<CODE> (kernel convention) |
| qualifiers | (none) |
| aliases | [FINANCING_AMOUNT_SOLD](FINANCING_AMOUNT_SOLD.md) |
| questions | `Q-D13-06`, `Q-D13-23`, `Q-D7-04` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueNumber`, unit unitCode iso4217:<CODE> (kernel convention) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#FINANCING_AMOUNT`
