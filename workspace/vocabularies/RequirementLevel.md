---
id: "enum:RequirementLevel"
kind: "enum"
module: "D5"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D5.graphql#L92-L98"]
aliases: ["requirement level"]
capabilities: ["get"]
cardDigest: "sha256:a4a4ab4bed73acda345d14d7d4cb0b4b2506b18be7b2dff1d00ff8822f1290f5"
---
# Enum RequirementLevel

Pinned RequirementLevel (kept): how strongly the source requires the step (CQ-PR-02).

Id `enum:RequirementLevel` · module [D5](../modules/D5.md) · 5 values · used by 1 fields · raw SDL [sdl:RequirementLevel](../sdl/RequirementLevel.graphql)

## Values (5)

| value | description |
| --- | --- |
| `ESSENTIAL` |  |
| `RECOMMENDED` |  |
| `OPTIONAL` |  |
| `CONDITIONAL` |  |
| `NOT_STATED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [ProtocolStep](../nodes/ProtocolStep.md).`requirementLevel`
