---
id: "enum:PlantPart"
kind: "enum"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D1.graphql#L112-L127"]
aliases: ["plant part"]
capabilities: ["get"]
cardDigest: "sha256:46a031a40a0f8ff0b034485ec5f77b8222924c1b9bf7d6e56be9e18d6cd400f7"
---
# Enum PlantPart

Plant or fungal part a botanical preparation is made from (21 CFR 101.36 requires it; TGA ashwagandha leaf vs root).

Id `enum:PlantPart` · module [D1](../modules/D1.md) · 14 values · used by 1 fields · raw SDL [sdl:PlantPart](../sdl/PlantPart.graphql)

## Values (14)

| value | description |
| --- | --- |
| `ROOT` |  |
| `RHIZOME` |  |
| `LEAF` |  |
| `AERIAL_PARTS` |  |
| `FLOWER` |  |
| `FRUIT` |  |
| `SEED` |  |
| `BARK` |  |
| `STEM` |  |
| `WHOLE_PLANT` |  |
| `RESIN_OR_EXUDATE` |  |
| `FRUITING_BODY` |  |
| `MYCELIUM` |  |
| `OTHER_PART` |  |

Any value not listed here is not allowed in this release.

## Used by

- [IngredientMaterial](../nodes/IngredientMaterial.md).`plantPart`
