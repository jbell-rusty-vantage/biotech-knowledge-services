---
id: "pred:INTERPRETS_RESULT"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#INTERPRETS_RESULT"]
aliases: ["interprets result"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:d85ac99f1404dbaf3a1e074edefbc475fa5b65f3d16248ec1ac0120b8460143d"
---
# Predicate INTERPRETS_RESULT

| | |
| --- | --- |
| id | `pred:INTERPRETS_RESULT` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [ChemicalSubstance](../nodes/ChemicalSubstance.md), [StudyResult](../nodes/StudyResult.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#INTERPRETS_RESULT`
