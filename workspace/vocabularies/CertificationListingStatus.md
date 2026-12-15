---
id: "enum:CertificationListingStatus"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D8.graphql#L290-L296"]
aliases: ["certification listing status"]
capabilities: ["get"]
cardDigest: "sha256:4dd9d7f9afa192b4199cd3b7308cc44588bd7eafe9b9d5849528bbf9dbcb5b29"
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
