---
id: "enum:MaterialGrade"
kind: "enum"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D1.graphql#L103-L109"]
aliases: ["material grade"]
capabilities: ["get"]
cardDigest: "sha256:87496da9c38d07982bfe1d35afda99301af71b30701e969a5f01456b64dfd75e"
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
