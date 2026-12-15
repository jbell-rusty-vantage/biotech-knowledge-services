---
id: "enum:ChannelKind"
kind: "enum"
module: "D9"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D9.graphql#L29-L44"]
aliases: ["channel kind"]
capabilities: ["get"]
cardDigest: "sha256:c5c9edb496ffd0da06c0c6e1bd5640d87997a6154efb93a8798b1431294783df"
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
