---
id: "enum:RequirementBasis"
kind: "enum"
module: "D5"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D5.graphql#L101-L105"]
aliases: ["requirement basis"]
capabilities: ["get"]
cardDigest: "sha256:2b02dcefd3e2aa750563293005403f23efba0465e85bef24b77ed0098ca0b916"
---
# Enum RequirementBasis

Pinned RequirementBasis (kept): who decided the requirement level.

Id `enum:RequirementBasis` · module [D5](../modules/D5.md) · 3 values · used by 1 fields · raw SDL [sdl:RequirementBasis](../sdl/RequirementBasis.graphql)

## Values (3)

| value | description |
| --- | --- |
| `STATED_BY_SOURCE` |  |
| `EDITORIAL_INFERENCE` |  |
| `NOT_STATED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [ProtocolStep](../nodes/ProtocolStep.md).`requirementBasis`
