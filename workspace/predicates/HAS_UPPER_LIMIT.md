---
id: "pred:HAS_UPPER_LIMIT"
kind: "predicate"
module: "D5"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_UPPER_LIMIT"]
aliases: ["has upper limit","UPPER_LIMIT_FOR_POPULATION","upper limit for population"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:c6a795d1cbdf60e174acafe4149aaf3460fca9b0fb5cdd132fc9e610d111af4e"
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
