---
id: "pred:STATED_REASON"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#STATED_REASON"]
aliases: ["stated reason"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:0d990f94a9aa3779f3e4ae74c0e3309c4cd52d7559dcff4fa7e063b7ff5be1f2"
---
# Predicate STATED_REASON

| | |
| --- | --- |
| id | `pred:STATED_REASON` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D13](../modules/D13.md) |
| subject types | [Event](../nodes/Event.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D13-08`, `Q-D13-15` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#STATED_REASON`
