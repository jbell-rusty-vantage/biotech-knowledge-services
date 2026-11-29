---
id: "enum:ReportItemKind"
kind: "enum"
module: "D10"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D10.graphql#L50-L53"]
aliases: ["report item kind"]
capabilities: ["get"]
cardDigest: "sha256:5b70a1a3c5f7171738a71ea5d7d44b255b4ba8e8ce8675bc440db9d5f5186be6"
---
# Enum ReportItemKind

Granularity of a ReportItem. Sentences are not graph nodes: they stay in the sealed report ledger (verification.v1 report_assertion with offsets) and are reached through the item's body offsets.

Id `enum:ReportItemKind` · module [D10](../modules/D10.md) · 2 values · used by 1 fields · raw SDL [sdl:ReportItemKind](../sdl/ReportItemKind.graphql)

## Values (2)

| value | description |
| --- | --- |
| `SECTION` |  |
| `ROW` |  |

Any value not listed here is not allowed in this release.

## Used by

- [ReportItem](../nodes/ReportItem.md).`itemKind`
