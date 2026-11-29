---
id: "enum:ModelField"
kind: "enum"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D14.graphql#L313-L325"]
aliases: ["model field"]
capabilities: ["get"]
cardDigest: "sha256:7bd230be7718dfc0a6ba9edcc0df5455f9146ec09c97613234006ef2d3db6a81"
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
