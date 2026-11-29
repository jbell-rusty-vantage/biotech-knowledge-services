---
id: "enum:ConditionKind"
kind: "enum"
module: "D2"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D2.graphql#L147-L152"]
aliases: ["condition kind"]
capabilities: ["get"]
cardDigest: "sha256:edb479a5adf5d1c24584d523b8983ee41781766e92792a30356e2776adc0ca99"
---
# Enum ConditionKind

Kind of Condition (absorbs the pinned RiskFactor as RISK_STATE).

Id `enum:ConditionKind` · module [D2](../modules/D2.md) · 4 values · used by 1 fields · raw SDL [sdl:ConditionKind](../sdl/ConditionKind.graphql)

## Values (4)

| value | description |
| --- | --- |
| `DISEASE` |  |
| `SYNDROME` |  |
| `PHENOTYPE` |  |
| `RISK_STATE` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Condition](../nodes/Condition.md).`conditionKind`
