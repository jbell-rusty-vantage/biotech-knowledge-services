---
id: "enum:RecallStatus"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D8.graphql#L175-L180"]
aliases: ["recall status"]
capabilities: ["get"]
cardDigest: "sha256:a2ab2fa9e23ee84e2ccc24c7d39373dda126f6cc3c3afe56c7d6fb183a05b986"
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
