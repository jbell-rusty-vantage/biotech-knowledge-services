---
id: "enum:AnalysisSetKind"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D3.graphql#L182-L190"]
aliases: ["analysis set kind"]
capabilities: ["get"]
cardDigest: "sha256:ba6419639cd4b04ef15b01f62b0b68eca9a2e3d000d2d43392b66161534e3a70"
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
