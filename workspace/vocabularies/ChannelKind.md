---
id: "enum:ChannelKind"
kind: "enum"
module: "D9"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D9.graphql#L29-L44"]
aliases: ["channel kind"]
capabilities: ["get"]
cardDigest: "sha256:8e01482ea2f5a9cd95439d6936764e6e3e1c4aeae2f45e3a70e08a9d33b7fdb1"
---
# Enum ChannelKind

Kind of editorial container. An online community is a FORUM; a handle on any platform (named or pseudonymous) is an ACCOUNT.

Id `enum:ChannelKind` · module [D9](../modules/D9.md) · 8 values · used by 1 fields · raw SDL [sdl:ChannelKind](../sdl/ChannelKind.graphql)

## Values (8)

| value | description |
| --- | --- |
| `SHOW` | Podcast or video series published as numbered or dated works (Huberman Lab, Lifespan). |
| `VIDEO_CHANNEL` | A video platform channel that is not organized as one show. |
| `NEWSLETTER` |  |
| `BLOG_OR_SITE` | A blog, personal site or company education site that publishes articles and protocol pages. |
| `NEWS_OUTLET` |  |
| `ACCOUNT` | A platform account or handle (X, Instagram, TikTok, a forum member). Its operator may be unknown (isPseudonymous). |
| `FORUM` | A discussion community: web forum, subreddit, Discord server. |
| `EVENT_SERIES` | The media channel of a recurring meeting (conference talk recordings). |

Any value not listed here is not allowed in this release.

## Used by

- [Channel](../nodes/Channel.md).`channelKind`
