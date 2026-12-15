---
id: "enum:ClaimLifecycleState"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L490-L497"]
aliases: ["claim lifecycle state"]
capabilities: ["get"]
cardDigest: "sha256:e7ad3357b4e54b8571865212017efcf4cbac2d6d80860b7d54cf7a8bd78d90cb"
---
# Enum ClaimLifecycleState

Projection cache of where a Claim is in the scientific loop; authority is its Assessments and Reports.

Id `enum:ClaimLifecycleState` · module [K](../modules/K.md) · 6 values · used by 1 fields · raw SDL [sdl:ClaimLifecycleState](../sdl/ClaimLifecycleState.graphql)

## Values (6)

| value | description |
| --- | --- |
| `EXTRACTED` |  |
| `IGNORED` |  |
| `MONITORED` |  |
| `QUEUED_FOR_RESEARCH` |  |
| `UNDER_RESEARCH` |  |
| `REPORTED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Claim](../nodes/Claim.md).`lifecycleState`
