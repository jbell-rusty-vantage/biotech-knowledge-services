---
id: "enum:TargetStatus"
kind: "enum"
module: "D5"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D5.graphql#L59-L62"]
aliases: ["target status"]
capabilities: ["get"]
cardDigest: "sha256:99d3ae29457153a63656ec9ebb9952c2deccb0e5f602ad67d0b0a217e05ad71e"
---
# Enum TargetStatus

Lifecycle of a vocabulary target (vocab-targets.yaml); a deprecated target keeps its node and names `replacedBy`.

Id `enum:TargetStatus` · module [D5](../modules/D5.md) · 2 values · used by 1 fields · raw SDL [sdl:TargetStatus](../sdl/TargetStatus.graphql)

## Values (2)

| value | description |
| --- | --- |
| `ACTIVE` |  |
| `DEPRECATED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Target](../nodes/Target.md).`status`
