---
id: "enum:EffectDirection"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L500-L506"]
aliases: ["effect direction"]
capabilities: ["get"]
cardDigest: "sha256:cfcd5b96b493a16b192c9f36c971cd86eb4a61ac53ceae4c2b7d880755bd0232"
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
