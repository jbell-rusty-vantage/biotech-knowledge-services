---
id: "enum:BrandKind"
kind: "enum"
module: "D7"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D7.graphql#L261-L267"]
aliases: ["brand kind"]
capabilities: ["get"]
cardDigest: "sha256:91db455f1b9142c4d1f95939bb7f0d91715907bb29f9fa054466aed858885a74"
---
# Enum BrandKind

What a brand is presented on. An ingredient trade name ('Niagen', 'KSM-66') is D1 IngredientMaterial.brandName plus D8 mark ownership, not a Brand.

Id `enum:BrandKind` · module [D7](../modules/D7.md) · 5 values · used by 1 fields · raw SDL [sdl:BrandKind](../sdl/BrandKind.graphql)

## Values (5)

| value | description |
| --- | --- |
| `CONSUMER_PRODUCT` |  |
| `CLINIC_OR_SERVICE` |  |
| `FOOD_OR_RESTAURANT` |  |
| `MEDIA` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Brand](../nodes/Brand.md).`brandKind`
