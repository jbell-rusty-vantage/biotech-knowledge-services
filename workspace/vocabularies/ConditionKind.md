---
id: "enum:ConditionKind"
kind: "enum"
module: "D2"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D2.graphql#L147-L152"]
aliases: ["condition kind"]
capabilities: ["get"]
cardDigest: "sha256:f3d33c8bd979831f76b274113889532d1483e9e3bf71bf21c7e6c27333ddeb96"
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
