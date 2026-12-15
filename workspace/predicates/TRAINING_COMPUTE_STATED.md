---
id: "pred:TRAINING_COMPUTE_STATED"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#TRAINING_COMPUTE_STATED"]
aliases: ["training compute stated"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:fa84aa9935d265024070793e454f8729541ca0af4754c6add6694ee661cb84bc"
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
