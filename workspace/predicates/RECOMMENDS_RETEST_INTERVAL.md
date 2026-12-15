---
id: "pred:RECOMMENDS_RETEST_INTERVAL"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#RECOMMENDS_RETEST_INTERVAL"]
aliases: ["recommends retest interval"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:89b4e98510285b97d85fe642981cbb51a8a1cb70381e9c5220c81e36bb0700cc"
---
# Predicate RECOMMENDS_RETEST_INTERVAL

| | |
| --- | --- |
| id | `pred:RECOMMENDS_RETEST_INTERVAL` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D4](../modules/D4.md) |
| subject types | [LabTest](../nodes/LabTest.md), [Organization](../nodes/Organization.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D4-05` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#RECOMMENDS_RETEST_INTERVAL`
