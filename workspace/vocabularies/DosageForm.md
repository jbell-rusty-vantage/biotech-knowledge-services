---
id: "enum:DosageForm"
kind: "enum"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D6.graphql#L105-L118"]
aliases: ["dosage form"]
capabilities: ["get"]
cardDigest: "sha256:6bbc8594896d31eb5c7ef3de05d2d927980aff4feb9ad051ad3928a126efff40"
---
# Enum DosageForm

Consumer-distinguishing dosage or serving form of a variant.

Id `enum:DosageForm` · module [D6](../modules/D6.md) · 12 values · used by 1 fields · raw SDL [sdl:DosageForm](../sdl/DosageForm.graphql)

## Values (12)

| value | description |
| --- | --- |
| `CAPSULE` |  |
| `SOFTGEL` |  |
| `TABLET` |  |
| `GUMMY` |  |
| `POWDER` |  |
| `STICK_PACK` |  |
| `LIQUID` |  |
| `BAR` |  |
| `MEAL_ITEM` |  |
| `DEVICE` |  |
| `KIT` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [ProductVariant](../nodes/ProductVariant.md).`dosageForm`
