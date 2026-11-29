---
id: "enum:OrgRoleKind"
kind: "enum"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D7.graphql#L180-L193"]
aliases: ["org role kind"]
capabilities: ["get"]
cardDigest: "sha256:2e38bd40e35d78b62f80a7a60a83e704f940ec55507dd04686cc3f7cf702abc9"
---
# Enum OrgRoleKind

Normalized role kind on HOLDS_ROLE (source codes such as Sinclair's F/A/B, SEC 'Director' / 'Executive Officer' / 'Promoter', ICMJE items map here; the printed code stays in the authorizing Assertion's qualifier roleText:, R-30).

Id `enum:OrgRoleKind` · module [D7](../modules/D7.md) · 12 values · used by 1 fields · raw SDL [sdl:OrgRoleKind](../sdl/OrgRoleKind.graphql)

## Values (12)

| value | description |
| --- | --- |
| `FOUNDER` |  |
| `DIRECTOR` |  |
| `CHAIR` |  |
| `BOARD_OBSERVER` |  |
| `EXECUTIVE_OFFICER` |  |
| `EMPLOYEE` |  |
| `ADVISOR` |  |
| `CONSULTANT` |  |
| `MANAGING_MEMBER_OR_GENERAL_PARTNER` |  |
| `PROMOTER` |  |
| `EDITOR` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- `RoleEdgeProperties`.`roleKind`
