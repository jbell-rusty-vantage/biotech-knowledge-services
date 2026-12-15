---
id: "enum:ReportKind"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L509-L516"]
aliases: ["report kind"]
capabilities: ["get"]
cardDigest: "sha256:a645e320147be40f376164ef0ead6b85785a9ce4faba45a2dcd4c5a7d29f85aa"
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
