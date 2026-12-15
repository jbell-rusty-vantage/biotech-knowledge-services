---
id: "enum:ReviewAction"
kind: "enum"
module: "D5"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D5.graphql#L160-L166"]
aliases: ["review action"]
capabilities: ["get"]
cardDigest: "sha256:cec09b5ffd591bc966e38687f4fc96f17e8cbf24b8338a42b2d02bf202849903"
---
# Enum ReviewAction

Action a REVIEW step prescribes when its trigger fires (pinned ReviewTriggerAction).

Id `enum:ReviewAction` · module [D5](../modules/D5.md) · 5 values · used by 1 fields · raw SDL [sdl:ReviewAction](../sdl/ReviewAction.graphql)

## Values (5)

| value | description |
| --- | --- |
| `REVIEW` |  |
| `PAUSE_STEP` |  |
| `STOP_PROTOCOL` |  |
| `ADJUST_DOSE` |  |
| `CONTACT_CLINICIAN` |  |

Any value not listed here is not allowed in this release.

## Used by

- [ProtocolStep](../nodes/ProtocolStep.md).`reviewAction`
