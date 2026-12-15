---
id: "enum:ContentStatementKind"
kind: "enum"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D1.graphql#L215-L222"]
aliases: ["content statement kind"]
capabilities: ["get"]
cardDigest: "sha256:fc2e2a480fce287db07571503b0c7522af8721c0477cbbde12d494810c7de105"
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
