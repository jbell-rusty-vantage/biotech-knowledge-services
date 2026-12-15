---
id: "enum:MaterialGrade"
kind: "enum"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D1.graphql#L103-L109"]
aliases: ["material grade"]
capabilities: ["get"]
cardDigest: "sha256:8e2506fc9e763c07b61a0e5f76ab03d9d93b34a16fff0dea4d5ae7d50f17b8c8"
---
# Enum MaterialGrade

Grade under which a material is sold (10-K: food-grade vs pharmaceutical-grade Niagen).

Id `enum:MaterialGrade` · module [D1](../modules/D1.md) · 5 values · used by 1 fields · raw SDL [sdl:MaterialGrade](../sdl/MaterialGrade.graphql)

## Values (5)

| value | description |
| --- | --- |
| `FOOD_GRADE` |  |
| `PHARMACEUTICAL_GRADE` |  |
| `COMPENDIAL` |  |
| `TECHNICAL` |  |
| `UNSPECIFIED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [IngredientMaterial](../nodes/IngredientMaterial.md).`grade`
