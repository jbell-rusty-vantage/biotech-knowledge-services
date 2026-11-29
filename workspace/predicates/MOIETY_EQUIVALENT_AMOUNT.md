---
id: "pred:MOIETY_EQUIVALENT_AMOUNT"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#MOIETY_EQUIVALENT_AMOUNT"]
aliases: ["moiety equivalent amount"]
capabilities: ["get"]
cardDigest: "sha256:7b31d197c363a6ab722c34df7abb204c7f5adae1588a180490dc02d8b507a277"
---
# Predicate MOIETY_EQUIVALENT_AMOUNT

| | |
| --- | --- |
| id | `pred:MOIETY_EQUIVALENT_AMOUNT` |
| kind | **computation** |
| route | **computation** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [StudyArm](../nodes/StudyArm.md) |
| object types | [ChemicalSubstance](../nodes/ChemicalSubstance.md) |
| literal forms |  |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-PF-01`, `Q-D1-02`, `Q-D1-24`, `Q-D6-02` |

## Typed edge or Assertion only

Computation predicate: produced by a registered derivation rule / trusted job, never by an ordinary proposal; it is not source evidence.

## Write route

No ordinary proposal writes this predicate. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#MOIETY_EQUIVALENT_AMOUNT`
