---
id: "pred:STATED_CASE_COUNT"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#STATED_CASE_COUNT"]
aliases: ["stated case count"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:6cf6cfdd62a5e58567170b9840c629dbd8d793a90991250bc70fff65eab4e1b8"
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
