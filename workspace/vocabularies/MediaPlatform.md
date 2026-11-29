---
id: "enum:MediaPlatform"
kind: "enum"
module: "D9"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D9.graphql#L47-L63"]
aliases: ["media platform"]
capabilities: ["get"]
cardDigest: "sha256:900c7bf2a18ab2b9964209b48582b30ca6c13b44483cb481b36ccfdcbe7657ea"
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
