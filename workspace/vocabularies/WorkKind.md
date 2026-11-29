---
id: "enum:WorkKind"
kind: "enum"
module: "D9"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D9.graphql#L66-L82"]
aliases: ["work kind"]
capabilities: ["get"]
cardDigest: "sha256:cc0f6ed7a7f2e0bd516972b5bc171fa8eaf99da1b192c65209acf5a614152d18"
---
# Enum WorkKind

Kind of media work. Scholarly works (articles, preprints, notices) are D3 Publications, not media works.

Id `enum:WorkKind` · module [D9](../modules/D9.md) · 13 values · used by 1 fields · raw SDL [sdl:WorkKind](../sdl/WorkKind.graphql)

## Values (13)

| value | description |
| --- | --- |
| `PODCAST_EPISODE` |  |
| `VIDEO` |  |
| `LIVESTREAM` |  |
| `TALK_RECORDING` |  |
| `NEWSLETTER_ISSUE` |  |
| `ARTICLE` |  |
| `WEB_PAGE` | A protocol, product-education or self-disclosure page that is quoted as a work. |
| `PRESS_RELEASE` |  |
| `SOCIAL_POST` |  |
| `FORUM_THREAD` |  |
| `BOOK` |  |
| `IMAGE` | A still image, chart or figure tracked as a work so its reuse across sources is visible (absorbs MediaAsset). |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [MediaWork](../nodes/MediaWork.md).`workKind`
