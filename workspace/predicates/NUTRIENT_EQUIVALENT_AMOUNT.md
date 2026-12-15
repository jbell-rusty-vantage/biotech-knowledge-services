---
id: "pred:NUTRIENT_EQUIVALENT_AMOUNT"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#NUTRIENT_EQUIVALENT_AMOUNT"]
aliases: ["nutrient equivalent amount"]
capabilities: ["get"]
cardDigest: "sha256:9d0b927724a8723c66f1bd912ea2d18eadd690f415e0990cbd6a389c3266d7ea"
---
# Predicate NUTRIENT_EQUIVALENT_AMOUNT

| | |
| --- | --- |
| id | `pred:NUTRIENT_EQUIVALENT_AMOUNT` |
| kind | **computation** |
| route | **computation** |
| status | registered |
| registrar | [D1](../modules/D1.md) |
| subject types | (none) |
| object types | [Constituent](../nodes/Constituent.md) |
| literal forms |  |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-PF-01`, `Q-D1-02` |

## Typed edge or Assertion only

Computation predicate: produced by a registered derivation rule / trusted job, never by an ordinary proposal; it is not source evidence.

## Write route

No ordinary proposal writes this predicate. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#NUTRIENT_EQUIVALENT_AMOUNT`
