---
id: "enum:AppearanceRole"
kind: "enum"
module: "D9"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D9.graphql#L103-L114"]
aliases: ["appearance role"]
capabilities: ["get"]
cardDigest: "sha256:b540b96a037b66806f030b5027bc4fe7dd8817e45bc8bbc3717d0d9e14b65f0a"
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
