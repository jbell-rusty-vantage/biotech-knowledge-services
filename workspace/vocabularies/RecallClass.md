---
id: "enum:RecallClass"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D8.graphql#L167-L172"]
aliases: ["recall class"]
capabilities: ["get"]
cardDigest: "sha256:9e56d106aaf3f1fdddc2380e946569f93055ede2a666adbdd0936bececab1e90"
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
