---
id: "enum:BrandKind"
kind: "enum"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D7.graphql#L261-L267"]
aliases: ["brand kind"]
capabilities: ["get"]
cardDigest: "sha256:411e08be7e8af20a8be53c21f6a01bcdb8097ba7ad66aceefbd0c33827b4293b"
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
