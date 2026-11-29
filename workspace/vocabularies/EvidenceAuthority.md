---
id: "enum:EvidenceAuthority"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L350-L357"]
aliases: ["evidence authority"]
capabilities: ["get"]
cardDigest: "sha256:531be6b6841ea2175687e9bcfe3956840a47fdbce61dd43da4fa047614e00eb4"
---
# Enum EvidenceAuthority

verification.v1 SourceAuthorityVector.authority, per evidence edge (is this source fit for this kind of claim).

Id `enum:EvidenceAuthority` · module [K](../modules/K.md) · 6 values · used by 1 fields · raw SDL [sdl:EvidenceAuthority](../sdl/EvidenceAuthority.graphql)

## Values (6)

| value | description |
| --- | --- |
| `PRIMARY` |  |
| `AUTHORITATIVE_AGGREGATOR` |  |
| `INDEPENDENT` |  |
| `SECONDARY` |  |
| `PROMOTIONAL` |  |
| `UNKNOWN` |  |

Any value not listed here is not allowed in this release.

## Used by

- `EvidenceEdgeProperties`.`authority`
