---
id: "pred:HAS_UPPER_LIMIT"
kind: "predicate"
module: "D5"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_UPPER_LIMIT"]
aliases: ["has upper limit","UPPER_LIMIT_FOR_POPULATION","upper limit for population"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:9af31e963c3c3c9d17fd7ebd1b10eac0a2b038f522b6dc7f30c7c7d0f4a0616c"
---
# Predicate HAS_UPPER_LIMIT

| | |
| --- | --- |
| id | `pred:HAS_UPPER_LIMIT` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D5](../modules/D5.md) |
| subject types | [Constituent](../nodes/Constituent.md) |
| object types | (none) |
| literal forms | `valueNumber`, `valueString` (unitCode (UCUM) |
| qualifiers | `ageBand`, `e.g.`, `intakeScope`, `limitKind`, `population` · required `population` |
| aliases | [UPPER_LIMIT_FOR_POPULATION](UPPER_LIMIT_FOR_POPULATION.md) |
| questions | `CQ-PF-01`, `Q-D1-02`, `Q-D1-03`, `Q-D1-11`, `Q-D1-12`, `Q-D1-15`, `Q-D1-19`, `Q-D1-24`, `Q-D5-03`, `Q-D5-06`, `Q-D5-09`, `Q-D5-11`, `Q-D5-21`, `Q-D5-24`, `Q-D5-26`, `Q-D6-09` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueNumber`, `valueString`, unit unitCode (UCUM) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#HAS_UPPER_LIMIT`
