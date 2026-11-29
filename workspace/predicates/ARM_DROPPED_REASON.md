---
id: "pred:ARM_DROPPED_REASON"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#ARM_DROPPED_REASON"]
aliases: ["arm dropped reason"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:4a81b8f96d90d08fb4af41c61e31cf7327e2a5c4f31231ac4a440f18da07c1ff"
---
# Predicate ARM_DROPPED_REASON

| | |
| --- | --- |
| id | `pred:ARM_DROPPED_REASON` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [StudyArm](../nodes/StudyArm.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D3-01` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#ARM_DROPPED_REASON`
