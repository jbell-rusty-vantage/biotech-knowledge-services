---
id: "enum:DataAssetKind"
kind: "enum"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D14.graphql#L328-L338"]
aliases: ["data asset kind"]
capabilities: ["get"]
cardDigest: "sha256:f75c73292ac089803462557331c19312db30fe3ef13a2d6a579dd20fd0f2a430"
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
