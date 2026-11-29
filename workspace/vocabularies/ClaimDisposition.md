---
id: "enum:ClaimDisposition"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L483-L487"]
aliases: ["claim disposition"]
capabilities: ["get"]
cardDigest: "sha256:1978265c1d18bda703878ea68c64c385f93a86ea9465a02d72244b6df4e7c7be"
---
# Enum ClaimDisposition

Vetting disposition of a claim (00-DIRECTIVE 3.4).

Id `enum:ClaimDisposition` · module [K](../modules/K.md) · 3 values · used by 1 fields · raw SDL [sdl:ClaimDisposition](../sdl/ClaimDisposition.graphql)

## Values (3)

| value | description |
| --- | --- |
| `IGNORE` |  |
| `MONITOR` |  |
| `RESEARCH` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Assessment](../nodes/Assessment.md).`disposition`
