---
id: "enum:OptionDisposition"
kind: "enum"
module: "D10"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D10.graphql#L77-L83"]
aliases: ["option disposition"]
capabilities: ["get"]
cardDigest: "sha256:d8f23a906d3700dfe32e70131efee1bb94c41c87e4e0bf17123cb3f3481a34c6"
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
