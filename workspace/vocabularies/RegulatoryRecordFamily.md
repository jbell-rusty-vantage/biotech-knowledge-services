---
id: "enum:RegulatoryRecordFamily"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D8.graphql#L63-L69"]
aliases: ["regulatory record family"]
capabilities: ["get"]
cardDigest: "sha256:26791071c4054555a14367268fe491a5a84413fc4ff5b449dadff52a6c9b022c"
---
# Enum RegulatoryRecordFamily

Coarse family of a RegulatoryRecordKind, stored for one-hop filtering (all enforcement records of a firm; all market-access records of an ingredient).

Id `enum:RegulatoryRecordFamily` · module [D8](../modules/D8.md) · 5 values · used by 1 fields · raw SDL [sdl:RegulatoryRecordFamily](../sdl/RegulatoryRecordFamily.graphql)

## Values (5)

| value | description |
| --- | --- |
| `MARKET_ACCESS` |  |
| `SCIENTIFIC_ASSESSMENT` |  |
| `PETITION` |  |
| `ENFORCEMENT` |  |
| `ADJUDICATION` |  |

Any value not listed here is not allowed in this release.

## Used by

- [RegulatoryRecord](../nodes/RegulatoryRecord.md).`recordFamily`
