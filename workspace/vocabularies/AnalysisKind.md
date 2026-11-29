---
id: "enum:AnalysisKind"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D3.graphql#L240-L247"]
aliases: ["analysis kind"]
capabilities: ["get"]
cardDigest: "sha256:4be99860bccb3fae426b4c838ef8e651199bfaedf1adb510a48d2cf4e6a75c94"
---
# Enum AnalysisKind

Confirmatory status of an analysis as the stating source declares it.

Id `enum:AnalysisKind` · module [D3](../modules/D3.md) · 6 values · used by 1 fields · raw SDL [sdl:AnalysisKind](../sdl/AnalysisKind.graphql)

## Values (6)

| value | description |
| --- | --- |
| `PRIMARY_PRESPECIFIED` |  |
| `SECONDARY_PRESPECIFIED` |  |
| `SUBGROUP_PRESPECIFIED` |  |
| `SUBGROUP_POST_HOC` |  |
| `EXPLORATORY` |  |
| `SAFETY` |  |

Any value not listed here is not allowed in this release.

## Used by

- [StudyResult](../nodes/StudyResult.md).`analysisKind`
