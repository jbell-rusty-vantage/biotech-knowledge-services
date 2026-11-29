---
id: "enum:FoodVariantKind"
kind: "enum"
module: "D12"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D12.graphql#L87-L95"]
aliases: ["food variant kind"]
capabilities: ["get"]
cardDigest: "sha256:74cc84ac2231171e5734860a239306b522af593b3131066859c63b83a08d083c"
---
# Enum FoodVariantKind

Axis on which a FoodItem differs from the base food named by its VARIANT_OF Assertion (predicate-only; pinned FoodVariantKind plus BASE for records with no base).

Id `enum:FoodVariantKind` · module [D12](../modules/D12.md) · 7 values · used by 1 fields · raw SDL [sdl:FoodVariantKind](../sdl/FoodVariantKind.graphql)

## Values (7)

| value | description |
| --- | --- |
| `BASE` |  |
| `PREPARATION` |  |
| `PROCESSING` |  |
| `CULTIVAR_OR_BREED` |  |
| `PRODUCTION_SYSTEM` |  |
| `PLANT_OR_ANIMAL_PART` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [FoodItem](../nodes/FoodItem.md).`variantKind`
