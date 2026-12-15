---
id: "enum:SpeechAct"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L250-L258"]
aliases: ["speech act"]
capabilities: ["get"]
cardDigest: "sha256:7981befefec7f76fadf75ea6972e5a5cf99deb87218e849318c05096a3cbebd3"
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
