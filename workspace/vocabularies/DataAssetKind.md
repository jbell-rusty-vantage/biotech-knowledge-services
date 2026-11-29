---
id: "enum:DataAssetKind"
kind: "enum"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D14.graphql#L328-L338"]
aliases: ["data asset kind"]
capabilities: ["get"]
cardDigest: "sha256:f3c147c0d43ab098343ed0a536ad0a6eec8099e64b3d536affa1d7e0504c1a1f"
---
# Enum DataAssetKind

Kind of data asset.

Id `enum:DataAssetKind` · module [D14](../modules/D14.md) · 9 values · used by 1 fields · raw SDL [sdl:DataAssetKind](../sdl/DataAssetKind.graphql)

## Values (9)

| value | description |
| --- | --- |
| `SEQUENCE_CORPUS` |  |
| `STRUCTURE_SET` |  |
| `SINGLE_CELL_ATLAS` |  |
| `PERTURBATION_SCREEN` |  |
| `ASSAY_SET` |  |
| `IMAGE_SET` |  |
| `CLINICAL_COHORT` |  |
| `LITERATURE_CORPUS` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [DataAssetVersion](../nodes/DataAssetVersion.md).`assetKind`
