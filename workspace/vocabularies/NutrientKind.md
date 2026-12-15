---
id: "enum:NutrientKind"
kind: "enum"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D1.graphql#L159-L166"]
aliases: ["nutrient kind"]
capabilities: ["get"]
cardDigest: "sha256:a27c0890995bd8faa2cab17d0d22f93edfff6fc1a6e6c3473c82de7036b2c593"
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
