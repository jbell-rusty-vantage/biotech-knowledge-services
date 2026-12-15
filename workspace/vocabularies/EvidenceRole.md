---
id: "enum:EvidenceRole"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L336-L341"]
aliases: ["evidence role"]
capabilities: ["get"]
cardDigest: "sha256:191dfb017e6bc41cda791756d4ddf3539f730714423e1d9c476cb46bbe773702"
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
