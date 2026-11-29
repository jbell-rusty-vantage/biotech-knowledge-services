---
id: "pred:NUTRIENT_EQUIVALENT_AMOUNT"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#NUTRIENT_EQUIVALENT_AMOUNT"]
aliases: ["nutrient equivalent amount"]
capabilities: ["get"]
cardDigest: "sha256:9aa2389fc2172271efe4db99f949ea527b6cb1923f9041483c52bbfa1361fcd1"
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
