---
id: "enum:ClaimType"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L224-L239"]
aliases: ["claim type"]
capabilities: ["get"]
cardDigest: "sha256:80719dce7251777cab663f85a2ceb7e2a6ccfc57a9fb421f81c7ad3d0d45b30e"
---
# Enum ClaimType

verification.v1 ClaimTypeSchema.

Id `enum:ClaimType` · module [K](../modules/K.md) · 14 values · used by 2 fields · raw SDL [sdl:ClaimType](../sdl/ClaimType.graphql)

## Values (14)

| value | description |
| --- | --- |
| `ATTRIBUTE` |  |
| `RELATIONSHIP` |  |
| `MEASUREMENT` |  |
| `CAPABILITY` |  |
| `COMPATIBILITY` |  |
| `TEMPORAL` |  |
| `CAUSAL` |  |
| `COMPARATIVE` |  |
| `METHODOLOGICAL` |  |
| `DEFINITION` |  |
| `EVENT` |  |
| `PROVENANCE` |  |
| `RECOMMENDATION` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Assertion](../nodes/Assertion.md).`claimType`
- [Claim](../nodes/Claim.md).`claimType`
