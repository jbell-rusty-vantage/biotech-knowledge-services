---
id: "pred:STATED_CASE_COUNT"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#STATED_CASE_COUNT"]
aliases: ["stated case count"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:b0dce3902fe03f8d880067575d674c03687ad3e84c7eeffa34e326c2f173395c"
---
# Predicate STATED_CASE_COUNT

| | |
| --- | --- |
| id | `pred:STATED_CASE_COUNT` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D13](../modules/D13.md) |
| subject types | [Event](../nodes/Event.md) |
| object types | (none) |
| literal forms | `valueNumber` (unitCode {subjects}) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D13-26` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueNumber`, unit unitCode {subjects}) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#STATED_CASE_COUNT`
