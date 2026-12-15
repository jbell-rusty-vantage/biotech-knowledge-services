---
id: "enum:FoodVariantKind"
kind: "enum"
module: "D12"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D12.graphql#L87-L95"]
aliases: ["food variant kind"]
capabilities: ["get"]
cardDigest: "sha256:97bbbbeb1c4edcc05f05e15308c657708a550e7aba015903f3e0f309e8053cf5"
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
