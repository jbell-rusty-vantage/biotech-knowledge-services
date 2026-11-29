---
id: "enum:AssessmentStatus"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L475-L480"]
aliases: ["assessment status"]
capabilities: ["get"]
cardDigest: "sha256:339c22be18e90c95f7d9951ff3c9bac3e0c50c5aba07a3ed994cd4c433113247"
---
# Enum AssessmentStatus

Workflow state of an Assessment or Report record; not a verdict.

Id `enum:AssessmentStatus` · module [K](../modules/K.md) · 4 values · used by 2 fields · raw SDL [sdl:AssessmentStatus](../sdl/AssessmentStatus.graphql)

## Values (4)

| value | description |
| --- | --- |
| `PROPOSED` |  |
| `ACCEPTED` |  |
| `SUPERSEDED` |  |
| `WITHDRAWN` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Assessment](../nodes/Assessment.md).`status`
- [Report](../nodes/Report.md).`status`
