---
id: "pred:TRAINING_COMPUTE_STATED"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#TRAINING_COMPUTE_STATED"]
aliases: ["training compute stated"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:0a47bd90d0965816d0efbe6a6ee424fce7cdd571c4131de071280599d63d8b12"
---
# Predicate TRAINING_COMPUTE_STATED

| | |
| --- | --- |
| id | `pred:TRAINING_COMPUTE_STATED` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D14](../modules/D14.md) |
| subject types | [ModelVersion](../nodes/ModelVersion.md) |
| object types | (none) |
| literal forms | `valueNumber`, `valueString` (FLOP or GPU-hours as stated) |
| qualifiers | `precision` |
| aliases | (none) |
| questions | `Q-D14-01` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueNumber`, `valueString`, unit FLOP or GPU-hours as stated) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#TRAINING_COMPUTE_STATED`
