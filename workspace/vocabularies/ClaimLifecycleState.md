---
id: "enum:ClaimLifecycleState"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L490-L497"]
aliases: ["claim lifecycle state"]
capabilities: ["get"]
cardDigest: "sha256:e1bb1e28ee2e2212b609b85e4b220143ed1d80236dde25eb6704751ce68e7ce4"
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
