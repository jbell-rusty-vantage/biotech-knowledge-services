---
id: "enum:FoodDataSystem"
kind: "enum"
module: "D12"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D12.graphql#L98-L108"]
aliases: ["food data system"]
capabilities: ["get"]
cardDigest: "sha256:cb254d2413c3e89c8ced8afa20cc64be74ebd02c8165f12cd7adde359e8963cd"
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
