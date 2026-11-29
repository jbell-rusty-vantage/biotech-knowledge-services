---
id: "enum:RecallStatus"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D8.graphql#L175-L180"]
aliases: ["recall status"]
capabilities: ["get"]
cardDigest: "sha256:22753b100488b0d267595c60d354113020fb9d2b79eec99fc0fcea80e535d00d"
---
# Enum RecallStatus

Recall status as last stated by the recall record (openFDA `status`).

Id `enum:RecallStatus` · module [D8](../modules/D8.md) · 4 values · used by 1 fields · raw SDL [sdl:RecallStatus](../sdl/RecallStatus.graphql)

## Values (4)

| value | description |
| --- | --- |
| `ONGOING` |  |
| `COMPLETED` |  |
| `TERMINATED` |  |
| `PENDING` |  |

Any value not listed here is not allowed in this release.

## Used by

- [RegulatoryRecord](../nodes/RegulatoryRecord.md).`recallStatus`
