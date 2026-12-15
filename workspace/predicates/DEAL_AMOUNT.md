---
id: "pred:DEAL_AMOUNT"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#DEAL_AMOUNT"]
aliases: ["deal amount"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:2b337b7f22cd09c3b7927b6cbaae2bf6cf71223c748c215f8cfcf1fc2ccaa48f"
---
# Predicate DEAL_AMOUNT

| | |
| --- | --- |
| id | `pred:DEAL_AMOUNT` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D14](../modules/D14.md) |
| subject types | [Event](../nodes/Event.md) |
| object types | (none) |
| literal forms | `valueNumber`, `valueString` (unitCode iso4217:<CODE>) |
| qualifiers | `amountKind`, `amountBasis` · required `amountKind` |
| aliases | (none) |
| questions | `Q-D14-08` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueNumber`, `valueString`, unit unitCode iso4217:<CODE>) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#DEAL_AMOUNT`
