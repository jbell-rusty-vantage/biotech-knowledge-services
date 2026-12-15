---
id: "pred:INTERFERES_WITH"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#INTERFERES_WITH"]
aliases: ["interferes with"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:fd270275d4947f215bdf4af57fbc0a9a19b082e1811dbd4c545db62651b4ecd6"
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
