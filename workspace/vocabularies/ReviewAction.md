---
id: "enum:ReviewAction"
kind: "enum"
module: "D5"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D5.graphql#L160-L166"]
aliases: ["review action"]
capabilities: ["get"]
cardDigest: "sha256:11bad2704e36fda791f8bbaecbca769d770fd6e828c25c04164a409442acbbe6"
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
