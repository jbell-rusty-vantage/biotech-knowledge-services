---
id: "enum:ResultValueQualifier"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D8.graphql#L245-L253"]
aliases: ["result value qualifier"]
capabilities: ["get"]
cardDigest: "sha256:56948a8b648ea48f199397d92d6a18cec105b39be51e56cb642717f493282331"
---
# Enum ResultValueQualifier

Qualifier of a reported value.

Id `enum:ResultValueQualifier` · module [D8](../modules/D8.md) · 7 values · used by 1 fields · raw SDL [sdl:ResultValueQualifier](../sdl/ResultValueQualifier.graphql)

## Values (7)

| value | description |
| --- | --- |
| `EXACT` |  |
| `APPROXIMATE` |  |
| `NOT_DETECTED` |  |
| `BELOW_DETECTION_LIMIT` |  |
| `BELOW_REPORTING_LIMIT` |  |
| `ABOVE_RANGE` |  |
| `UNKNOWN` |  |

Any value not listed here is not allowed in this release.

## Used by

- [QualityResult](../nodes/QualityResult.md).`valueQualifier`
