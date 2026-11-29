---
id: "enum:EvidenceRole"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L336-L341"]
aliases: ["evidence role"]
capabilities: ["get"]
cardDigest: "sha256:a7d9c1c2b0c45709928362730f6409146035bfafa54b4aa8e328b13e19820cfe"
---
# Enum EvidenceRole

verification.v1 EvidenceRoleSchema.

Id `enum:EvidenceRole` · module [K](../modules/K.md) · 4 values · used by 1 fields · raw SDL [sdl:EvidenceRole](../sdl/EvidenceRole.graphql)

## Values (4)

| value | description |
| --- | --- |
| `SUPPORTS` |  |
| `CONTRADICTS` |  |
| `QUALIFIES` |  |
| `CONTEXT` |  |

Any value not listed here is not allowed in this release.

## Used by

- `EvidenceEdgeProperties`.`role`
