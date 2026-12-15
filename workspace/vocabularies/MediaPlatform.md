---
id: "enum:MediaPlatform"
kind: "enum"
module: "D9"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D9.graphql#L47-L63"]
aliases: ["media platform"]
capabilities: ["get"]
cardDigest: "sha256:9501ed78559ac915f8caf6515caf337f0b2635ef22454638d00fffc84668a2d7"
---
# Enum MediaPlatform

Distribution platform of a channel (replaces the pinned Platform node).

Id `enum:MediaPlatform` · module [D9](../modules/D9.md) · 15 values · used by 1 fields · raw SDL [sdl:MediaPlatform](../sdl/MediaPlatform.graphql)

## Values (15)

| value | description |
| --- | --- |
| `RSS` |  |
| `APPLE_PODCASTS` |  |
| `SPOTIFY` |  |
| `YOUTUBE` |  |
| `SUBSTACK` |  |
| `X` |  |
| `INSTAGRAM` |  |
| `TIKTOK` |  |
| `FACEBOOK` |  |
| `LINKEDIN` |  |
| `REDDIT` |  |
| `DISCORD` |  |
| `WEB_FORUM` |  |
| `WEB` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Channel](../nodes/Channel.md).`platform`
