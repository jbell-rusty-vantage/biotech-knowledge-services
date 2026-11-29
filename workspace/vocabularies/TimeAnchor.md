---
id: "enum:TimeAnchor"
kind: "enum"
module: "D5"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D5.graphql#L108-L122"]
aliases: ["time anchor"]
capabilities: ["get"]
cardDigest: "sha256:7d063fdb3169aa5bb52760a0d7d7bdd284fd18561f8eaf4449d8dba98e210826"
---
# Enum TimeAnchor

Anchor a step's timing is relative to (pinned TimeOfDay, renamed; offsets in offsetMinutesMin/Max, negative = before).

Id `enum:TimeAnchor` · module [D5](../modules/D5.md) · 13 values · used by 1 fields · raw SDL [sdl:TimeAnchor](../sdl/TimeAnchor.graphql)

## Values (13)

| value | description |
| --- | --- |
| `UPON_WAKING` |  |
| `MORNING` |  |
| `AFTERNOON` |  |
| `EVENING` |  |
| `BEDTIME` |  |
| `PRE_MEAL` |  |
| `WITH_MEAL` |  |
| `POST_MEAL` |  |
| `FASTED` |  |
| `PRE_EXERCISE` |  |
| `POST_EXERCISE` |  |
| `ANYTIME` |  |
| `NOT_STATED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [ProtocolStep](../nodes/ProtocolStep.md).`timeAnchor`
