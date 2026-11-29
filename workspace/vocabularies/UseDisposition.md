---
id: "enum:UseDisposition"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L526-L530"]
aliases: ["use disposition"]
capabilities: ["get"]
cardDigest: "sha256:8bd3dc008ee19653fcab116620ede0651d07a228d4968d3952343b5e72d7f135"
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
