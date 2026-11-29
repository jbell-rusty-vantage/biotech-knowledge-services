---
id: "enum:DispersionKind"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D3.graphql#L283-L290"]
aliases: ["dispersion kind"]
capabilities: ["get"]
cardDigest: "sha256:05cc20ec830c0584a5f2ab79018cbe9f2ec20b33da45368a6f1018dc5069320f"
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
