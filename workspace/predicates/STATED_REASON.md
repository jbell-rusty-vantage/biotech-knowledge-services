---
id: "pred:STATED_REASON"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#STATED_REASON"]
aliases: ["stated reason"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:69b79c4bbe59aaf11c0ef02a3da5875b583d12a8bc1c942556b650509781bc7b"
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
