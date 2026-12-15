---
id: "enum:AllergenCode"
kind: "enum"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D6.graphql#L148-L165"]
aliases: ["allergen code"]
capabilities: ["get"]
cardDigest: "sha256:0028cbe78bfd92c0fa449a9dd377198045228d8d26fb639bdbe803f67a01e6c1"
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
