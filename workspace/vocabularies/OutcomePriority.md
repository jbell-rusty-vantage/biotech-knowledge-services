---
id: "enum:OutcomePriority"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D3.graphql#L200-L209"]
aliases: ["outcome priority"]
capabilities: ["get"]
cardDigest: "sha256:ceacf5b87aa4410dcebd5485d6a266e75d057059a478db612b61546b8b5e3950"
---
# Enum OutcomePriority

Priority one source declares for an outcome (registry version or publication).

Id `enum:OutcomePriority` · module [D3](../modules/D3.md) · 7 values · used by 1 fields · raw SDL [sdl:OutcomePriority](../sdl/OutcomePriority.graphql)

## Values (7)

| value | description |
| --- | --- |
| `UNDETERMINED` | The available evidence does not establish this source's declared priority for this outcome. |
| `PRIMARY` |  |
| `SECONDARY` |  |
| `OTHER_PRESPECIFIED` |  |
| `EXPLORATORY` |  |
| `POST_HOC` |  |
| `SAFETY` |  |

Any value not listed here is not allowed in this release.

## Used by

- [OutcomeDefinition](../nodes/OutcomeDefinition.md).`priority`
