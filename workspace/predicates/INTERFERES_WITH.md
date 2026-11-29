---
id: "pred:INTERFERES_WITH"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#INTERFERES_WITH"]
aliases: ["interferes with"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:9a0d69bd53f20b000a8f706793c748d8855fdf822a07c0e7e897d86f52e722e4"
---
# Predicate INTERFERES_WITH

| | |
| --- | --- |
| id | `pred:INTERFERES_WITH` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D4](../modules/D4.md) |
| subject types | [AssayVersion](../nodes/AssayVersion.md), [Device](../nodes/Device.md) |
| object types | [Condition](../nodes/Condition.md) |
| literal forms |  |
| qualifiers | `direction`, `threshold` |
| aliases | (none) |
| questions | `Q-D4-11` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (value fields) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#INTERFERES_WITH`
