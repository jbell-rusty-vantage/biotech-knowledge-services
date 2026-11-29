---
id: "enum:TargetStatus"
kind: "enum"
module: "D5"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D5.graphql#L59-L62"]
aliases: ["target status"]
capabilities: ["get"]
cardDigest: "sha256:a9ff8b76647d29ba0a05692ea050abee0e806a39aed4dde5c96498c0bf0edb10"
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
