---
id: "pred:ADMINISTERED_AMOUNT"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#ADMINISTERED_AMOUNT"]
aliases: ["administered amount"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:41eed51e3a798648a48491d7709d09d2e287b2e3ed708cdc13a046ed0efa640f"
---
# Predicate ADMINISTERED_AMOUNT

| | |
| --- | --- |
| id | `pred:ADMINISTERED_AMOUNT` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [InterventionComponent](../nodes/InterventionComponent.md) |
| object types | (none) |
| literal forms | `valueNumber` (UCUM amount per period (e.g. mg/d)) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D1-08`, `Q-D11-02` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueNumber`, unit UCUM amount per period (e.g. mg/d)) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#ADMINISTERED_AMOUNT`
