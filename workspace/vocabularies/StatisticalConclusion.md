---
id: "enum:StatisticalConclusion"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D3.graphql#L262-L267"]
aliases: ["statistical conclusion"]
capabilities: ["get"]
cardDigest: "sha256:2b29f7d7c734f8076acd19e11f669b981ba21a93f41df712431aa1e0086b20e3"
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
