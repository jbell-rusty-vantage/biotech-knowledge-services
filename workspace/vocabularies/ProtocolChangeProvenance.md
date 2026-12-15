---
id: "enum:ProtocolChangeProvenance"
kind: "enum"
module: "D5"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D5.graphql#L65-L72"]
aliases: ["protocol change provenance"]
capabilities: ["get"]
cardDigest: "sha256:011f68951fbbabe4280284e3b05ae0bfe567e3be0aa4e2e2397fecb485716b9d"
---
# Enum ProtocolChangeProvenance

How a protocol edition was established (pinned ProtocolChangeProvenance, kept).

Id `enum:ProtocolChangeProvenance` · module [D5](../modules/D5.md) · 3 values · used by 1 fields · raw SDL [sdl:ProtocolChangeProvenance](../sdl/ProtocolChangeProvenance.graphql)

## Values (3)

| value | description |
| --- | --- |
| `SOURCE_VERSIONED` | The publisher versions the protocol (edition number, dated revision). |
| `SNAPSHOT_DIFF` | BellLabs observed a different canonical payload between two dated captures (pages versioned in place). |
| `THIRD_PARTY_REPORTED` | A third party reported the change. |

Any value not listed here is not allowed in this release.

## Used by

- [ProtocolEdition](../nodes/ProtocolEdition.md).`changeProvenance`
