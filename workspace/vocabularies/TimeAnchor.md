---
id: "enum:TimeAnchor"
kind: "enum"
module: "D5"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D5.graphql#L108-L122"]
aliases: ["time anchor"]
capabilities: ["get"]
cardDigest: "sha256:3426e90cd6c2f1719524b8f9ee38dfa6a472dfdf70028b79245640b2f19cdcda"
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
