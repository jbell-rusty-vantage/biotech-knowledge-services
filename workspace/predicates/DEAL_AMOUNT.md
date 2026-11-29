---
id: "pred:DEAL_AMOUNT"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#DEAL_AMOUNT"]
aliases: ["deal amount"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:46f5f1b4e0dfe853ec869e728fd632ace105ae2dc4175c7a11c701f647166b69"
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
