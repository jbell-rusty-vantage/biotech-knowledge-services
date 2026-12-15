---
id: "enum:BotanicalPreparationType"
kind: "enum"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D1.graphql#L130-L140"]
aliases: ["botanical preparation type"]
capabilities: ["get"]
cardDigest: "sha256:44aa02f54b6945087a3325ca17de5c6a6a8991244325ee367eb41e1632a94501"
---
# Enum BotanicalPreparationType

Preparation type of a botanical material (Ph. Eur. / EMA herbal preparation categories; LNHPD extract_type_desc).

Id `enum:BotanicalPreparationType` · module [D1](../modules/D1.md) · 9 values · used by 1 fields · raw SDL [sdl:BotanicalPreparationType](../sdl/BotanicalPreparationType.graphql)

## Values (9)

| value | description |
| --- | --- |
| `POWDERED_HERBAL_SUBSTANCE` |  |
| `DRY_EXTRACT` |  |
| `SOFT_EXTRACT` |  |
| `LIQUID_EXTRACT` |  |
| `TINCTURE` |  |
| `ESSENTIAL_OIL` |  |
| `FATTY_OIL` |  |
| `EXPRESSED_JUICE` |  |
| `OTHER_PREPARATION` |  |

Any value not listed here is not allowed in this release.

## Used by

- [IngredientMaterial](../nodes/IngredientMaterial.md).`preparationType`
