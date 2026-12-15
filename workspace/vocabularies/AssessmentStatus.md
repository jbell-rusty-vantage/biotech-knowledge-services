---
id: "enum:AssessmentStatus"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L475-L480"]
aliases: ["assessment status"]
capabilities: ["get"]
cardDigest: "sha256:b18d0f47e20b84f25fe68abc2b5e74d3c26fb69a12648a4971b387dae60e102f"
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
