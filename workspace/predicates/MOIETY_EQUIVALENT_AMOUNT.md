---
id: "pred:MOIETY_EQUIVALENT_AMOUNT"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#MOIETY_EQUIVALENT_AMOUNT"]
aliases: ["moiety equivalent amount"]
capabilities: ["get"]
cardDigest: "sha256:4cfc471cd5f680b436c4ccef9682e88a1468cb2ac6eb2a04f74e496d01037b3c"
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
