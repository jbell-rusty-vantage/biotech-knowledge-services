---
id: "enum:OutcomePriority"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D3.graphql#L200-L207"]
aliases: ["outcome priority"]
capabilities: ["get"]
cardDigest: "sha256:72cd7c3bdab0687208338176c94194d27febbe317d4ec4384a8e26d80bcc6db0"
---
# Enum OutcomePriority

Priority one source declares for an outcome (registry version or publication).

Id `enum:OutcomePriority` · module [D3](../modules/D3.md) · 6 values · used by 1 fields · raw SDL [sdl:OutcomePriority](../sdl/OutcomePriority.graphql)

## Values (6)

| value | description |
| --- | --- |
| `PRIMARY` |  |
| `SECONDARY` |  |
| `OTHER_PRESPECIFIED` |  |
| `EXPLORATORY` |  |
| `POST_HOC` |  |
| `SAFETY` |  |

Any value not listed here is not allowed in this release.

## Used by

- [OutcomeDefinition](../nodes/OutcomeDefinition.md).`priority`
