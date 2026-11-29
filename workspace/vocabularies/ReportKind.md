---
id: "enum:ReportKind"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L509-L516"]
aliases: ["report kind"]
capabilities: ["get"]
cardDigest: "sha256:3c00b705408706df002670b5db0c8796314ce6f6d35e49d6a9c053d63b83e7b3"
---
# Enum ReportKind

Kind of published artifact. STUDY_APPRAISAL (R-SV11): the scientific appraisal of one or more studies (the Knowledge Services report kind study_appraisal); reportKindRef carries the versioned kind reference.

Id `enum:ReportKind` · module [K](../modules/K.md) · 6 values · used by 1 fields · raw SDL [sdl:ReportKind](../sdl/ReportKind.graphql)

## Values (6)

| value | description |
| --- | --- |
| `EVIDENCE_REPORT` |  |
| `ANSWER` |  |
| `COMPARISON` |  |
| `PROFILE` |  |
| `RECOMMENDATION` |  |
| `STUDY_APPRAISAL` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Report](../nodes/Report.md).`reportKind`
