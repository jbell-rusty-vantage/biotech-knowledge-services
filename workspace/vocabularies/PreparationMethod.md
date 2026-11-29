---
id: "enum:PreparationMethod"
kind: "enum"
module: "D12"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D12.graphql#L62-L84"]
aliases: ["preparation method"]
capabilities: ["get"]
cardDigest: "sha256:6be6124dfd2193189db1a4d1cc507b1a177774e89c1c0b74fb53f2200e6f6773"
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
