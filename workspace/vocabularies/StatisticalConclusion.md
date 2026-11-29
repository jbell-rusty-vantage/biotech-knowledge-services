---
id: "enum:StatisticalConclusion"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D3.graphql#L256-L261"]
aliases: ["statistical conclusion"]
capabilities: ["get"]
cardDigest: "sha256:7617af3215ae118582f525cdc56c659b69432039cf5e53ea13e98742ddc55731"
---
# Enum StatisticalConclusion

Statistical conclusion as stated by the source (never recomputed into this field); carries no favorable / unfavorable judgment (directive 3.2).

Id `enum:StatisticalConclusion` · module [D3](../modules/D3.md) · 4 values · used by 1 fields · raw SDL [sdl:StatisticalConclusion](../sdl/StatisticalConclusion.graphql)

## Values (4)

| value | description |
| --- | --- |
| `SIGNIFICANT` |  |
| `NOT_SIGNIFICANT` |  |
| `NOT_TESTED` |  |
| `NOT_REPORTED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [StudyResult](../nodes/StudyResult.md).`statisticalConclusion`
