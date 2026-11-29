---
id: "enum:AnalysisSetKind"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D3.graphql#L182-L190"]
aliases: ["analysis set kind"]
capabilities: ["get"]
cardDigest: "sha256:976540cfcdc9d63e70595bed161ccb2c3c25edff8fc14c1dde862d2ce8372f43"
---
# Enum AnalysisSetKind

(no description)

Id `enum:AnalysisSetKind` · module [D3](../modules/D3.md) · 7 values · used by 2 fields · raw SDL [sdl:AnalysisSetKind](../sdl/AnalysisSetKind.graphql)

## Values (7)

| value | description |
| --- | --- |
| `INTENTION_TO_TREAT` |  |
| `MODIFIED_INTENTION_TO_TREAT` |  |
| `PER_PROTOCOL` |  |
| `SAFETY_SET` |  |
| `COMPLETERS` |  |
| `OTHER` |  |
| `NOT_REPORTED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [StudyPopulation](../nodes/StudyPopulation.md).`analysisSet`
- [StudyResult](../nodes/StudyResult.md).`analysisPopulation`
