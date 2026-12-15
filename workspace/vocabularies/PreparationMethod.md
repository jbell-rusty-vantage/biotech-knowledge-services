---
id: "enum:PreparationMethod"
kind: "enum"
module: "D12"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D12.graphql#L62-L84"]
aliases: ["preparation method"]
capabilities: ["get"]
cardDigest: "sha256:f0b25b041a58db8459e7c3cafc00d7b332c218585e6bdbd13774f1cec8f66b72"
---
# Enum PreparationMethod

The preparation a reference-food record names (FDC 170027 raw vs 170030 baked). Verbatim descriptors stay in FoodItem.processingVerbatim.

Id `enum:PreparationMethod` · module [D12](../modules/D12.md) · 21 values · used by 1 fields · raw SDL [sdl:PreparationMethod](../sdl/PreparationMethod.graphql)

## Values (21)

| value | description |
| --- | --- |
| `RAW` |  |
| `BOILED` |  |
| `STEAMED` |  |
| `BAKED` |  |
| `ROASTED` |  |
| `FRIED_DEEP` |  |
| `FRIED_PAN` |  |
| `GRILLED_OR_BARBECUED` |  |
| `MICROWAVED` |  |
| `SOUS_VIDE` |  |
| `FERMENTED` |  |
| `DRIED` |  |
| `SMOKED` |  |
| `CURED` |  |
| `CANNED` |  |
| `REFINED` |  |
| `PASTEURIZED` |  |
| `STORED` |  |
| `MULTIPLE` |  |
| `OTHER` |  |
| `NOT_STATED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [FoodItem](../nodes/FoodItem.md).`preparationMethod`
