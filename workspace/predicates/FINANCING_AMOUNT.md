---
id: "pred:FINANCING_AMOUNT"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#FINANCING_AMOUNT"]
aliases: ["financing amount","FINANCING_AMOUNT_SOLD","financing amount sold"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:d4adb217024f8e188bc82c1905952c3b7ae2a1b3a20082caf1806eff1ca3c08d"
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
