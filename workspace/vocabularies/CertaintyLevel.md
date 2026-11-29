---
id: "enum:CertaintyLevel"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L378-L384"]
aliases: ["certainty level"]
capabilities: ["get"]
cardDigest: "sha256:ec0398d1b618ff226ce10e0faabc52c15837e728c9eac2bac1106d4cef0942e7"
---
# Enum CertaintyLevel

Certainty of a graded assessment (GRADE-style levels; scheme in Assessment.gradeScheme).

Id `enum:CertaintyLevel` · module [K](../modules/K.md) · 5 values · used by 1 fields · raw SDL [sdl:CertaintyLevel](../sdl/CertaintyLevel.graphql)

## Values (5)

| value | description |
| --- | --- |
| `HIGH` |  |
| `MODERATE` |  |
| `LOW` |  |
| `VERY_LOW` |  |
| `NOT_GRADED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Assessment](../nodes/Assessment.md).`certainty`
