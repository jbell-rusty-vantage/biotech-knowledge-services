---
id: "enum:FoodDataSystem"
kind: "enum"
module: "D12"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D12.graphql#L98-L108"]
aliases: ["food data system"]
capabilities: ["get"]
cardDigest: "sha256:37a489cbc944699d01a2560cb5f8557c0c81fdd8a580eea1f3364a76a10f9e03"
---
# Enum FoodDataSystem

The reference system that defines a FoodItem record. Branded/GTIN records (FDC Branded Foods, Open Food Facts) are D6 Products, not FoodItems.

Id `enum:FoodDataSystem` · module [D12](../modules/D12.md) · 9 values · used by 1 fields · raw SDL [sdl:FoodDataSystem](../sdl/FoodDataSystem.graphql)

## Values (9)

| value | description |
| --- | --- |
| `FDC_FOUNDATION` |  |
| `FDC_SR_LEGACY` |  |
| `FDC_SURVEY_FNDDS` |  |
| `FDC_EXPERIMENTAL` |  |
| `PHENOL_EXPLORER` |  |
| `FOODON` |  |
| `NATIONAL_COMPOSITION_TABLE` |  |
| `CURATED` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [FoodItem](../nodes/FoodItem.md).`definingSystem`
