---
id: "enum:NutrientKind"
kind: "enum"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D1.graphql#L159-L166"]
aliases: ["nutrient kind"]
capabilities: ["get"]
cardDigest: "sha256:88852b704ea8f533b233a1e964e73a1cbfc33932fe56224142b86b039b2e89eb"
---
# Enum NutrientKind

Nutrient family (NUTRIENT constituents only).

Id `enum:NutrientKind` · module [D1](../modules/D1.md) · 6 values · used by 1 fields · raw SDL [sdl:NutrientKind](../sdl/NutrientKind.graphql)

## Values (6)

| value | description |
| --- | --- |
| `VITAMIN` |  |
| `MINERAL` |  |
| `MACRONUTRIENT` |  |
| `FATTY_ACID` |  |
| `AMINO_ACID` |  |
| `OTHER_NUTRIENT` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Constituent](../nodes/Constituent.md).`nutrientKind`
