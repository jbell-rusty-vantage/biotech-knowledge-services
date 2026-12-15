---
id: "enum:ModelTask"
kind: "enum"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D14.graphql#L267-L285"]
aliases: ["model task"]
capabilities: ["get"]
cardDigest: "sha256:68fb3014119e51ca6bcc404eb739ad5bb1b9bd84b2db364b6fe1aa8e79a80942"
---
# Enum ModelTask

Task a model performs (many-valued).

Id `enum:ModelTask` · module [D14](../modules/D14.md) · 17 values · used by 1 fields · raw SDL [sdl:ModelTask](../sdl/ModelTask.graphql)

## Values (17)

| value | description |
| --- | --- |
| `STRUCTURE_PREDICTION` |  |
| `CO_FOLDING` |  |
| `AFFINITY_PREDICTION` |  |
| `DOCKING_OR_POSE` |  |
| `FITNESS_OR_VARIANT_EFFECT` |  |
| `REPRESENTATION_LEARNING` |  |
| `SEQUENCE_GENERATION` |  |
| `CONDITIONAL_DESIGN` |  |
| `INVERSE_FOLDING` |  |
| `PERTURBATION_PREDICTION` |  |
| `REGULATORY_TRACK_PREDICTION` |  |
| `PROPERTY_OR_ADMET_PREDICTION` |  |
| `IMAGE_ANALYSIS` |  |
| `CLINICAL_PREDICTION` |  |
| `LITERATURE_OR_KNOWLEDGE` |  |
| `AGENTIC_RESEARCH` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [ModelVersion](../nodes/ModelVersion.md).`tasks`
