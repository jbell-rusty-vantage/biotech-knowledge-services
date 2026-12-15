---
id: "enum:ClaimDisposition"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L483-L487"]
aliases: ["claim disposition"]
capabilities: ["get"]
cardDigest: "sha256:15d0db21132bf47621143decdad9f2a143d319835532edbaf862556be254b00e"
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
