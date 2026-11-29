---
id: "enum:BioModality"
kind: "enum"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D14.graphql#L248-L264"]
aliases: ["bio modality"]
capabilities: ["get"]
cardDigest: "sha256:0eabc0c2c49b88e31add36646f0316fee316c603ee29fedc8c09bc974a0d7391"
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
