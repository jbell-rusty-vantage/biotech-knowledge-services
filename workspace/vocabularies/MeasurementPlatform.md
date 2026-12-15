---
id: "enum:MeasurementPlatform"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D4.graphql#L150-L162"]
aliases: ["measurement platform"]
capabilities: ["get"]
cardDigest: "sha256:1feb98dd39fee1d81d0389cb413cd2b433a28f15df8eb6c9732116aae377abb1"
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
