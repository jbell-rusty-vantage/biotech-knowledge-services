---
id: "enum:UseDisposition"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L526-L530"]
aliases: ["use disposition"]
capabilities: ["get"]
cardDigest: "sha256:d4e8c16e9dc4ebeee1ddfb3fd8f41af37ddee084ef063dd3333e7f550535c48d"
---
# Enum UseDisposition

Disposition of a use decision for one exact effect, use and audience (R-SV10). The decision itself is owned by PostgreSQL (Knowledge Services common component); the graph records the reference and the disposition it was applied under.

Id `enum:UseDisposition` · module [K](../modules/K.md) · 3 values · used by 1 fields · raw SDL [sdl:UseDisposition](../sdl/UseDisposition.graphql)

## Values (3)

| value | description |
| --- | --- |
| `ADMITTED` |  |
| `HELD` |  |
| `REJECTED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Assessment](../nodes/Assessment.md).`useDisposition`
