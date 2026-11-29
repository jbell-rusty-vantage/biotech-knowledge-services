---
id: "enum:ParticipantRole"
kind: "enum"
module: "D2"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D2.graphql#L61-L68"]
aliases: ["participant role"]
capabilities: ["get"]
cardDigest: "sha256:df4a18891b0081bbfceea35c3289b82ddc0e1e2a3d14096b736dadfdaef2b2c1"
---
# Enum ParticipantRole

Role of a participant in a mechanism, as the reference authority states it (absorbs the pinned RegulatorySign).

Id `enum:ParticipantRole` · module [D2](../modules/D2.md) · 6 values · used by 1 fields · raw SDL [sdl:ParticipantRole](../sdl/ParticipantRole.graphql)

## Values (6)

| value | description |
| --- | --- |
| `MEMBER` |  |
| `CATALYST` |  |
| `INPUT` |  |
| `OUTPUT` |  |
| `POSITIVE_REGULATOR` |  |
| `NEGATIVE_REGULATOR` |  |

Any value not listed here is not allowed in this release.

## Used by

- `MechanismReferenceProperties`.`participantRole`
