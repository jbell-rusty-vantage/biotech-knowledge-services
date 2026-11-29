---
id: "enum:EffectDirection"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L500-L506"]
aliases: ["effect direction"]
capabilities: ["get"]
cardDigest: "sha256:b0b96150661999a1a461179a083f7148e666e825b51af0e4611660ad206aed56"
---
# Enum EffectDirection

Direction of an effect on a target or goal (00-DIRECTIVE 3.2: harm is a direction on an assessment, never a property of an entity).

Id `enum:EffectDirection` · module [K](../modules/K.md) · 5 values · used by 1 fields · raw SDL [sdl:EffectDirection](../sdl/EffectDirection.graphql)

## Values (5)

| value | description |
| --- | --- |
| `BENEFIT` |  |
| `HARM` |  |
| `MIXED` |  |
| `NO_EFFECT` |  |
| `UNKNOWN` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Assessment](../nodes/Assessment.md).`effectDirection`
