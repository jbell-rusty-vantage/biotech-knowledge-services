---
id: "enum:MechanismSetting"
kind: "enum"
module: "D2"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D2.graphql#L99-L108"]
aliases: ["mechanism setting"]
capabilities: ["get"]
cardDigest: "sha256:a9e6c1cae47f1efe812d17cb98209593aafd843accdb76b1b73ddeb0adc332b8"
---
# Enum MechanismSetting

Experimental setting of a mechanism evidence context (round 0003 rule: measured where, in what).

Id `enum:MechanismSetting` · module [D2](../modules/D2.md) · 8 values · used by 2 fields · raw SDL [sdl:MechanismSetting](../sdl/MechanismSetting.graphql)

## Values (8)

| value | description |
| --- | --- |
| `IN_SILICO` |  |
| `IN_VITRO_CELL_FREE` |  |
| `IN_VITRO_CELL` |  |
| `EX_VIVO` |  |
| `IN_VIVO_NONMAMMAL` |  |
| `IN_VIVO_MAMMAL` |  |
| `HUMAN_OBSERVATIONAL` |  |
| `HUMAN_INTERVENTIONAL` |  |

Any value not listed here is not allowed in this release.

## Used by

- `MechanismProjectionProperties`.`highestSetting`
- [MechanismEvidenceContext](../nodes/MechanismEvidenceContext.md).`setting`
