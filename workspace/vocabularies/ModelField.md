---
id: "enum:ModelField"
kind: "enum"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D14.graphql#L313-L325"]
aliases: ["model field"]
capabilities: ["get"]
cardDigest: "sha256:4aee8832f48507c0dc96294a88bf904cf246866d853c092d1d7f3b974073b791"
---
# Enum ModelField

Fields a source was checked for and does not report (PR-05) on ModelVersion and DataAssetVersion.

Id `enum:ModelField` · module [D14](../modules/D14.md) · 11 values · used by 2 fields · raw SDL [sdl:ModelField](../sdl/ModelField.graphql)

## Values (11)

| value | description |
| --- | --- |
| `VERSION_LABEL` |  |
| `PARAMETER_COUNT` |  |
| `TRAINING_DATA` |  |
| `TRAINING_DATA_CUTOFF` |  |
| `TRAINING_COMPUTE` |  |
| `WEIGHTS_TERMS` |  |
| `CODE_TERMS` |  |
| `DATA_TERMS` |  |
| `ARCHITECTURE` |  |
| `RECORD_COUNT` |  |
| `SNAPSHOT_DATE` |  |

Any value not listed here is not allowed in this release.

## Used by

- [ModelVersion](../nodes/ModelVersion.md).`notReported`
- [DataAssetVersion](../nodes/DataAssetVersion.md).`notReported`
