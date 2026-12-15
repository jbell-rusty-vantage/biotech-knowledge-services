---
id: "enum:MaterialKind"
kind: "enum"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D1.graphql#L84-L92"]
aliases: ["material kind"]
capabilities: ["get"]
cardDigest: "sha256:2929bf778fc5dbc5cfe37d5c03cc2842b6a17ed4dc641ae6650dd2623b758265"
---
# Enum MaterialKind

What kind of actual material an IngredientMaterial is (absorbs the pinned Branded/Botanical/Microbial/Mixture subtypes; branded = brandName set).

Id `enum:MaterialKind` · module [D1](../modules/D1.md) · 7 values · used by 1 fields · raw SDL [sdl:MaterialKind](../sdl/MaterialKind.graphql)

## Values (7)

| value | description |
| --- | --- |
| `CHEMICALLY_DEFINED` |  |
| `BOTANICAL_PREPARATION` |  |
| `MICROBIAL_PREPARATION` |  |
| `MATERIAL_MIXTURE` |  |
| `PROTEIN_OR_ENZYME` |  |
| `UNRESOLVED` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [IngredientMaterial](../nodes/IngredientMaterial.md).`materialKind`
