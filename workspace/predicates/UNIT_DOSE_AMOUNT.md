---
id: "pred:UNIT_DOSE_AMOUNT"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#UNIT_DOSE_AMOUNT"]
aliases: ["unit dose amount"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:acd9f4e5ad1c75270103622901ccb827ff2dce448570975d20b02d41d054d488"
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
