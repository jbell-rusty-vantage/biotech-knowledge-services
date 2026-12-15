---
id: "enum:ResultValueQualifier"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D8.graphql#L245-L253"]
aliases: ["result value qualifier"]
capabilities: ["get"]
cardDigest: "sha256:4dbf4d97aa5ee8895ff39aa90f767cb1c46ac9fb84192b91ee1d5c399b79ac0a"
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
