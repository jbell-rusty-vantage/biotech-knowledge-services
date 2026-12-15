---
id: "pred:REPORTED_MEASUREMENT_ERROR"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#REPORTED_MEASUREMENT_ERROR"]
aliases: ["reported measurement error"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:70a9735ae2d61cc11c8ec00c7e08510ac1f163ba53e07dca5fdef00ac213199c"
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
