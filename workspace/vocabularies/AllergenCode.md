---
id: "enum:AllergenCode"
kind: "enum"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D6.graphql#L148-L165"]
aliases: ["allergen code"]
capabilities: ["get"]
cardDigest: "sha256:86ed728c524f2e4e66329c5104bf27d79e0b296df8afa155b5373512d0c93675"
---
# Enum AllergenCode

Declared allergens (FDA major food allergens plus the EU Annex II list).

Id `enum:AllergenCode` · module [D6](../modules/D6.md) · 16 values · used by 2 fields · raw SDL [sdl:AllergenCode](../sdl/AllergenCode.graphql)

## Values (16)

| value | description |
| --- | --- |
| `MILK` |  |
| `EGG` |  |
| `FISH` |  |
| `CRUSTACEAN_SHELLFISH` |  |
| `TREE_NUTS` |  |
| `PEANUTS` |  |
| `WHEAT` |  |
| `SOYBEANS` |  |
| `SESAME` |  |
| `CEREALS_CONTAINING_GLUTEN` |  |
| `CELERY` |  |
| `MUSTARD` |  |
| `LUPIN` |  |
| `MOLLUSCS` |  |
| `SULPHITES` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [LabelVersion](../nodes/LabelVersion.md).`containsAllergens`
- [LabelVersion](../nodes/LabelVersion.md).`mayContainAllergens`
