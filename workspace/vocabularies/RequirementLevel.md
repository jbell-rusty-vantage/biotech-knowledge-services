---
id: "enum:RequirementLevel"
kind: "enum"
module: "D5"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D5.graphql#L92-L98"]
aliases: ["requirement level"]
capabilities: ["get"]
cardDigest: "sha256:f869cb5dcaf3f3723d9e7be5ee5c50aad09349385b8ffebe221396c8cc7d85e1"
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
