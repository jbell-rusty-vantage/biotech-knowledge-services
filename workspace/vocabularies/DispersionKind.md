---
id: "enum:DispersionKind"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D3.graphql#L289-L296"]
aliases: ["dispersion kind"]
capabilities: ["get"]
cardDigest: "sha256:4b22d0572df8a0f91b28b0b5624e86853d55b532bf1c1742f9d755b3afa2f268"
---
# Enum DispersionKind

Kind of spread or interval the source reports around the estimate.

Id `enum:DispersionKind` · module [D3](../modules/D3.md) · 6 values · used by 2 fields · raw SDL [sdl:DispersionKind](../sdl/DispersionKind.graphql)

## Values (6)

| value | description |
| --- | --- |
| `CONFIDENCE_INTERVAL` |  |
| `STANDARD_DEVIATION` |  |
| `STANDARD_ERROR` |  |
| `INTERQUARTILE_RANGE` |  |
| `FULL_RANGE` |  |
| `NOT_REPORTED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [StudyResult](../nodes/StudyResult.md).`dispersionKind`
- [EvaluationResult](../nodes/EvaluationResult.md).`dispersionKind`
