---
id: "enum:ModelTask"
kind: "enum"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D14.graphql#L267-L285"]
aliases: ["model task"]
capabilities: ["get"]
cardDigest: "sha256:5acac64077af736b9450fafde3ae1e60bb866cd27a4a6d6ff7092a4af6351613"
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
