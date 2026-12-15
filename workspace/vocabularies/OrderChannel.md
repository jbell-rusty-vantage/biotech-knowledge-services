---
id: "enum:OrderChannel"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D4.graphql#L112-L117"]
aliases: ["order channel"]
capabilities: ["get"]
cardDigest: "sha256:2b0dc5cb06cb44a22dc26f835516575ec2681659902a1a29ae784dcace2c79a1"
---
# Enum OrderChannel

How a test is ordered.

Id `enum:OrderChannel` · module [D4](../modules/D4.md) · 4 values · used by 1 fields · raw SDL [sdl:OrderChannel](../sdl/OrderChannel.graphql)

## Values (4)

| value | description |
| --- | --- |
| `CLINICIAN_ORDERED` |  |
| `DIRECT_TO_CONSUMER` |  |
| `BOTH` |  |
| `RESEARCH_USE_ONLY` |  |

Any value not listed here is not allowed in this release.

## Used by

- [LabTest](../nodes/LabTest.md).`orderChannel`
