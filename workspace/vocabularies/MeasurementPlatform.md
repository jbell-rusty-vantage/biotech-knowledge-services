---
id: "enum:MeasurementPlatform"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D4.graphql#L150-L162"]
aliases: ["measurement platform"]
capabilities: ["get"]
cardDigest: "sha256:7a0cea901a983dc17f1e5723079f26c666e3ed01ac54b92c1762bee7236b9a97"
---
# Enum MeasurementPlatform

Technology platform of a measurement or of an algorithm's required input (absorbs pinned TechnologyPlatform).

Id `enum:MeasurementPlatform` · module [D4](../modules/D4.md) · 11 values · used by 2 fields · raw SDL [sdl:MeasurementPlatform](../sdl/MeasurementPlatform.graphql)

## Values (11)

| value | description |
| --- | --- |
| `ILLUMINA_450K` |  |
| `ILLUMINA_EPIC_V1` |  |
| `ILLUMINA_EPIC_V2` |  |
| `ILLUMINA_MSA` |  |
| `TARGETED_BISULFITE_SEQUENCING` |  |
| `WHOLE_GENOME_BISULFITE_SEQUENCING` |  |
| `LC_MS_TARGETED` |  |
| `CLINICAL_CHEMISTRY_ANALYZER` |  |
| `WEARABLE_PPG` |  |
| `CGM_SENSOR` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [AssayVersion](../nodes/AssayVersion.md).`platform`
- [AlgorithmVersion](../nodes/AlgorithmVersion.md).`inputPlatforms`
