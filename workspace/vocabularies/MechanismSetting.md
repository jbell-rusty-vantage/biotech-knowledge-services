---
id: "enum:MechanismSetting"
kind: "enum"
module: "D2"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D2.graphql#L99-L108"]
aliases: ["mechanism setting"]
capabilities: ["get"]
cardDigest: "sha256:bd3b478902b8b2d536ca18cc50bda696b0937b16c2881c3398e009b22b300683"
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
