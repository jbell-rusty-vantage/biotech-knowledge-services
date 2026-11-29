---
id: "enum:CertificationListingStatus"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D8.graphql#L290-L296"]
aliases: ["certification listing status"]
capabilities: ["get"]
cardDigest: "sha256:f5342e9467a694e1a61a8d29d4fbd32fafe4631ab45f9796df6928ab44c748d0"
---
# Enum CertificationListingStatus

Certifier listing status, latest observed (history is COVERS episodes plus snapshots).

Id `enum:CertificationListingStatus` · module [D8](../modules/D8.md) · 5 values · used by 1 fields · raw SDL [sdl:CertificationListingStatus](../sdl/CertificationListingStatus.graphql)

## Values (5)

| value | description |
| --- | --- |
| `LISTED` |  |
| `SUSPENDED` |  |
| `WITHDRAWN` |  |
| `EXPIRED` |  |
| `NOT_FOUND` |  |

Any value not listed here is not allowed in this release.

## Used by

- [CertificationListing](../nodes/CertificationListing.md).`status`
