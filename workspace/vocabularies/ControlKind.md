---
id: "enum:ControlKind"
kind: "enum"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D7.graphql#L249-L258"]
aliases: ["control kind"]
capabilities: ["get"]
cardDigest: "sha256:acb5786940706a61ab7533def694aab4d6868db4e4a0ae5f79e102cf03770b7f"
---
# Enum ControlKind

Kind of control on PARENT_OF. GROUP_MEMBER_UNSPECIFIED is 'an X company' / 'entities affiliated with X' with no ownership detail; ownership-chain questions exclude it unless asked.

Id `enum:ControlKind` · module [D7](../modules/D7.md) · 8 values · used by 1 fields · raw SDL [sdl:ControlKind](../sdl/ControlKind.graphql)

## Values (8)

| value | description |
| --- | --- |
| `DIRECT_CONSOLIDATION` |  |
| `ULTIMATE_CONSOLIDATION` |  |
| `WHOLLY_OWNED` |  |
| `MAJORITY_OWNED` |  |
| `GENERAL_PARTNER_OR_MANAGING_MEMBER` |  |
| `GROUP_MEMBER_UNSPECIFIED` |  |
| `DIVISION_OR_UNIT` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- `ControlEdgeProperties`.`controlKind`
