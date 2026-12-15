---
id: "pred:FIELD_NOT_REPORTED"
kind: "predicate"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#FIELD_NOT_REPORTED"]
aliases: ["field not reported"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:14b1c866689bfd40a621e2b7a5ea4ba7fd715778b7f74ac5f685e31d636bb6dc"
---
# Predicate FIELD_NOT_REPORTED

| | |
| --- | --- |
| id | `pred:FIELD_NOT_REPORTED` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [K](../modules/K.md) |
| subject types | [AlgorithmVersion](../nodes/AlgorithmVersion.md), [AssayVersion](../nodes/AssayVersion.md), [LabelVersion](../nodes/LabelVersion.md), [Metric](../nodes/Metric.md), [Source](../nodes/Source.md), [Study](../nodes/Study.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-AX-04`, `Q-D4-04` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#FIELD_NOT_REPORTED`
