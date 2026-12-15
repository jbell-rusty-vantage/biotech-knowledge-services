---
id: "enum:CertaintyLevel"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L378-L384"]
aliases: ["certainty level"]
capabilities: ["get"]
cardDigest: "sha256:e3f82a65286cf280732b48bfeaba5e2196ccc627135f5636da2c0a2dfc795022"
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
