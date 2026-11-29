---
id: "enum:BotanicalPreparationType"
kind: "enum"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D1.graphql#L130-L140"]
aliases: ["botanical preparation type"]
capabilities: ["get"]
cardDigest: "sha256:d2a962fb08adf746d6d2f7d11cca627d0f7d8bb12c178bd45816baeef4a042c9"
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
