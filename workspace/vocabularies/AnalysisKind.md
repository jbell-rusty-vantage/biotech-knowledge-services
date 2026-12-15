---
id: "enum:AnalysisKind"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D3.graphql#L242-L251"]
aliases: ["analysis kind"]
capabilities: ["get"]
cardDigest: "sha256:22cb06af22f88b3f109838ea4f6d7b795573bb7e92c6e64277841eb8c5178c66"
---
# Enum AnalysisKind

Confirmatory status of an analysis as the stating source declares it.

Id `enum:AnalysisKind` · module [D3](../modules/D3.md) · 7 values · used by 1 fields · raw SDL [sdl:AnalysisKind](../sdl/AnalysisKind.graphql)

## Values (7)

| value | description |
| --- | --- |
| `UNDETERMINED` | The available evidence does not establish this source's confirmatory classification. This value does not assert a post hoc or exploratory analysis. |
| `PRIMARY_PRESPECIFIED` |  |
| `SECONDARY_PRESPECIFIED` |  |
| `SUBGROUP_PRESPECIFIED` |  |
| `SUBGROUP_POST_HOC` |  |
| `EXPLORATORY` |  |
| `SAFETY` |  |

Any value not listed here is not allowed in this release.

## Used by

- [StudyResult](../nodes/StudyResult.md).`analysisKind`
