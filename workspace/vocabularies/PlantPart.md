---
id: "enum:PlantPart"
kind: "enum"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D1.graphql#L112-L127"]
aliases: ["plant part"]
capabilities: ["get"]
cardDigest: "sha256:d0f12079a3e34f35849f62120749ef5a3fc312d0b38bde8b2feffa36936215ab"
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
