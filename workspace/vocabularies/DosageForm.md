---
id: "enum:DosageForm"
kind: "enum"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D6.graphql#L105-L118"]
aliases: ["dosage form"]
capabilities: ["get"]
cardDigest: "sha256:1eccd7840ae471f4a3734e26d1acd4b637ad260cfcb34cd4425d0f2de44fa9c7"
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
