---
id: "enum:ProtocolChangeProvenance"
kind: "enum"
module: "D5"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D5.graphql#L65-L72"]
aliases: ["protocol change provenance"]
capabilities: ["get"]
cardDigest: "sha256:2114f6fb45b49ce81ea07bf062aa6cefd8e122ad42ba20a06764dcdb0d8fa53e"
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
