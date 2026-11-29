---
id: "enum:MaterialKind"
kind: "enum"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D1.graphql#L84-L92"]
aliases: ["material kind"]
capabilities: ["get"]
cardDigest: "sha256:045247441bacc7fd2aa611251edf9cd826d63a613bf07b15aeca646d87f5c505"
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
