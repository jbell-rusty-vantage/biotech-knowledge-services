---
id: "enum:ControlKind"
kind: "enum"
module: "D7"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D7.graphql#L249-L258"]
aliases: ["control kind"]
capabilities: ["get"]
cardDigest: "sha256:e7e38057106e331bf236df230d5a5336a9f3cc39b3c204793872174dcedfe81f"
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
