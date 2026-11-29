---
id: "enum:SpeechAct"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L250-L258"]
aliases: ["speech act"]
capabilities: ["get"]
cardDigest: "sha256:e244334b01ab03151096e15d5c4f95a9d580f0a04bf1ea4c9725b2d9f561db8b"
---
# Enum SpeechAct

What the asserter does with the proposition.

Id `enum:SpeechAct` · module [K](../modules/K.md) · 7 values · used by 2 fields · raw SDL [sdl:SpeechAct](../sdl/SpeechAct.graphql)

## Values (7)

| value | description |
| --- | --- |
| `STATES` |  |
| `REPORTS_PRACTICE` |  |
| `RECOMMENDS` |  |
| `CAUTIONS` |  |
| `SPECULATES` |  |
| `QUESTIONS` |  |
| `DENIES` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Assertion](../nodes/Assertion.md).`speechAct`
- [ProtocolStep](../nodes/ProtocolStep.md).`speechAct`
