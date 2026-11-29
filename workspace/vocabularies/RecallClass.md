---
id: "enum:RecallClass"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D8.graphql#L167-L172"]
aliases: ["recall class"]
capabilities: ["get"]
cardDigest: "sha256:a508dbefde3bab0124ae78e5f51480b209079fadab1f757d7bd2f5abd1146ce8"
---
# Enum RecallClass

FDA recall classification as stated by the recall record.

Id `enum:RecallClass` · module [D8](../modules/D8.md) · 4 values · used by 1 fields · raw SDL [sdl:RecallClass](../sdl/RecallClass.graphql)

## Values (4)

| value | description |
| --- | --- |
| `CLASS_I` |  |
| `CLASS_II` |  |
| `CLASS_III` |  |
| `NOT_YET_CLASSIFIED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [RegulatoryRecord](../nodes/RegulatoryRecord.md).`recallClass`
