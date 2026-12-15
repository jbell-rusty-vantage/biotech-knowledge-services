---
id: "enum:ReportItemKind"
kind: "enum"
module: "D10"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D10.graphql#L50-L53"]
aliases: ["report item kind"]
capabilities: ["get"]
cardDigest: "sha256:1ed5e89a3598dd43faefb0da1043b3a2cbc61dbb487aede402b991c3e9cb7a22"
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
