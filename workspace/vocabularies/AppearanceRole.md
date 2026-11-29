---
id: "enum:AppearanceRole"
kind: "enum"
module: "D9"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D9.graphql#L103-L114"]
aliases: ["appearance role"]
capabilities: ["get"]
cardDigest: "sha256:cb238118ce1b993d5b7d8de07023959fc84b76913643557da493eed4040f5724"
---
# Enum AppearanceRole

Role of a person in a media work (APPEARS_IN).

Id `enum:AppearanceRole` · module [D9](../modules/D9.md) · 9 values · used by 1 fields · raw SDL [sdl:AppearanceRole](../sdl/AppearanceRole.graphql)

## Values (9)

| value | description |
| --- | --- |
| `HOST` |  |
| `CO_HOST` |  |
| `GUEST` |  |
| `INTERVIEWER` |  |
| `PANELIST` |  |
| `PRESENTER` |  |
| `MODERATOR` |  |
| `AUTHOR` |  |
| `READER` | Reads a sponsor segment or narration without being host or guest. |

Any value not listed here is not allowed in this release.

## Used by

- `AppearanceEdgeProperties`.`appearanceRole`
