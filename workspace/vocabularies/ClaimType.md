---
id: "enum:ClaimType"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L224-L239"]
aliases: ["claim type"]
capabilities: ["get"]
cardDigest: "sha256:87051e923a304e20da9d8b7d1718a17d405d6f74d63bf98c44ce3335815a1828"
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
