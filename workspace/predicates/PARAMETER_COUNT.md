---
id: "pred:PARAMETER_COUNT"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#PARAMETER_COUNT"]
aliases: ["parameter count"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:6712d7a45a55d188fba1f75d85ee943739e5c1c20ab0cba91e79ac22912e8e6b"
---
# Predicate PARAMETER_COUNT

| | |
| --- | --- |
| id | `pred:PARAMETER_COUNT` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D14](../modules/D14.md) |
| subject types | [ModelVersion](../nodes/ModelVersion.md) |
| object types | (none) |
| literal forms | `valueNumber` |
| qualifiers | `countBasis` |
| aliases | (none) |
| questions | `Q-D14-01` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueNumber`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#PARAMETER_COUNT`
