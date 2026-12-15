---
id: "enum:BioModality"
kind: "enum"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D14.graphql#L248-L264"]
aliases: ["bio modality"]
capabilities: ["get"]
cardDigest: "sha256:b8500cb722665963fc192599a7dc9b6d5186e7a17d58e3f7798bd5248b9ab40e"
---
# Enum BioModality

Data modality of a model input or output or a data asset.

Id `enum:BioModality` · module [D14](../modules/D14.md) · 15 values · used by 3 fields · raw SDL [sdl:BioModality](../sdl/BioModality.graphql)

## Values (15)

| value | description |
| --- | --- |
| `PROTEIN_SEQUENCE` |  |
| `PROTEIN_STRUCTURE` |  |
| `NUCLEIC_ACID_SEQUENCE` |  |
| `SMALL_MOLECULE` |  |
| `BIOMOLECULAR_COMPLEX` |  |
| `SINGLE_CELL_EXPRESSION` |  |
| `PERTURBATION_RESPONSE` |  |
| `FUNCTIONAL_GENOMICS_TRACK` |  |
| `HISTOPATHOLOGY_IMAGE` |  |
| `MEDICAL_IMAGE` |  |
| `CELL_IMAGE` |  |
| `CLINICAL_RECORD` |  |
| `BIOMEDICAL_TEXT` |  |
| `LAB_PROTOCOL` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [ModelVersion](../nodes/ModelVersion.md).`inputModalities`
- [ModelVersion](../nodes/ModelVersion.md).`outputModalities`
- [DataAssetVersion](../nodes/DataAssetVersion.md).`modalities`
