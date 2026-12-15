---
id: "enum:ParticipantRole"
kind: "enum"
module: "D2"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D2.graphql#L61-L68"]
aliases: ["participant role"]
capabilities: ["get"]
cardDigest: "sha256:2a0bfa55912c85a69d56f4563aba346dd35c441f02f344fb070b1975f1d981d9"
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
