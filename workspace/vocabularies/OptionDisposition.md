---
id: "enum:OptionDisposition"
kind: "enum"
module: "D10"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D10.graphql#L77-L83"]
aliases: ["option disposition"]
capabilities: ["get"]
cardDigest: "sha256:cb42b2044e6a14aa35755e2faee2d33943eb4fa90a47949b692ad56941453a70"
---
# Enum OptionDisposition

Outcome of one option row in a published comparison (CQ-RC-01, CQ-RC-06). BLOCKED rows have rank null and BLOCKED_BY edges; NOT_EVALUATED rows are candidates the method could not score (missing facts).

Id `enum:OptionDisposition` · module [D10](../modules/D10.md) · 5 values · used by 1 fields · raw SDL [sdl:OptionDisposition](../sdl/OptionDisposition.graphql)

## Values (5)

| value | description |
| --- | --- |
| `SELECTED` |  |
| `ALTERNATIVE` |  |
| `REJECTED` |  |
| `BLOCKED` |  |
| `NOT_EVALUATED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [ReportItem](../nodes/ReportItem.md).`disposition`
