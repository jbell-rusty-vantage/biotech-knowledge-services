---
id: "pred:UNIT_DOSE_AMOUNT"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#UNIT_DOSE_AMOUNT"]
aliases: ["unit dose amount"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:47b46fde545f3c3e234a9aaad6c22e82083775184792fd42dd5a4ce1e4e6743e"
---
# Predicate UNIT_DOSE_AMOUNT

| | |
| --- | --- |
| id | `pred:UNIT_DOSE_AMOUNT` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [InterventionComponent](../nodes/InterventionComponent.md) |
| object types | (none) |
| literal forms | `valueNumber` (UCUM mass per unit (e.g. mg)) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-ST-02`, `Q-D1-08` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueNumber`, unit UCUM mass per unit (e.g. mg)) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#UNIT_DOSE_AMOUNT`
