---
id: "enum:RegulatoryRecordFamily"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D8.graphql#L63-L69"]
aliases: ["regulatory record family"]
capabilities: ["get"]
cardDigest: "sha256:d45588fec3c1db59d1af1f1952ece85bc9651715cecd288be4ff27519d4824f0"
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
