---
id: "pred:REPORTED_MEASUREMENT_ERROR"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#REPORTED_MEASUREMENT_ERROR"]
aliases: ["reported measurement error"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:c11a969f3fbf8b8ed9c175d2582fdec34f37afb5abf795286b24ce94bc3a3576"
---
# Predicate REPORTED_MEASUREMENT_ERROR

| | |
| --- | --- |
| id | `pred:REPORTED_MEASUREMENT_ERROR` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D4](../modules/D4.md) |
| subject types | [AssayVersion](../nodes/AssayVersion.md), [Device](../nodes/Device.md) |
| object types | (none) |
| literal forms |  |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D4-09` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (value fields) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#REPORTED_MEASUREMENT_ERROR`
