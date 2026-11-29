---
id: "pred:PARAMETER_COUNT"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#PARAMETER_COUNT"]
aliases: ["parameter count"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:3be90e16b9f288b9aec82da7767e48ed46947579c9ebcf9f36c6c4bd91fa4c53"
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
