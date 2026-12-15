---
id: "pred:ADMINISTERED_AMOUNT"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#ADMINISTERED_AMOUNT"]
aliases: ["administered amount"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:bf57c2f488dd991f11847886cbf1a7beec7f53ea1ae445cba739bef3fcb5d2f2"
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
