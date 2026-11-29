---
id: "enum:ContentStatementKind"
kind: "enum"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D1.graphql#L215-L222"]
aliases: ["content statement kind"]
capabilities: ["get"]
cardDigest: "sha256:1e6fdb8228fbcef15377bc834afe41d08580209117eca985138111370472680f"
---
# Enum ContentStatementKind

What kind of content statement a MATERIAL_CONTAINS episode records (declared vs measured vs calculated stay distinct).

Id `enum:ContentStatementKind` · module [D1](../modules/D1.md) · 6 values · used by 2 fields · raw SDL [sdl:ContentStatementKind](../sdl/ContentStatementKind.graphql)

## Values (6)

| value | description |
| --- | --- |
| `STANDARDIZATION_CLAIM` |  |
| `DEFINITIONAL_COMPOSITION` |  |
| `TYPICAL_COMPOSITION_REPORTED` |  |
| `MEASURED_IN_SAMPLE` |  |
| `QUALITATIVE_PROVIDES` |  |
| `CALCULATED` |  |

Any value not listed here is not allowed in this release.

## Used by

- `ContentEdgeProperties`.`statementKind`
- `FoodContentProperties`.`statementKind`
