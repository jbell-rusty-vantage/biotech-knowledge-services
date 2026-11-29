---
id: "enum:MarketStatus"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D8.graphql#L224-L228"]
aliases: ["market status"]
capabilities: ["get"]
cardDigest: "sha256:e7f90371331f9b7e8299cdc9b7d994228c7d938f451bf0cd799b29019f9ae418"
---
# Enum MarketStatus

Licence-level market status, separate from licence status (LNHPD: 'Licence Status: Active' with 'Market status: Not Marketed').

Id `enum:MarketStatus` · module [D8](../modules/D8.md) · 3 values · used by 1 fields · raw SDL [sdl:MarketStatus](../sdl/MarketStatus.graphql)

## Values (3)

| value | description |
| --- | --- |
| `MARKETED` |  |
| `NOT_MARKETED` |  |
| `UNKNOWN` |  |

Any value not listed here is not allowed in this release.

## Used by

- [LegalStatus](../nodes/LegalStatus.md).`marketStatus`
