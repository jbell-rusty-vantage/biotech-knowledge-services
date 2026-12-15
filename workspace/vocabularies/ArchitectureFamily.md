---
id: "enum:ArchitectureFamily"
kind: "enum"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D14.graphql#L288-L299"]
aliases: ["architecture family"]
capabilities: ["get"]
cardDigest: "sha256:a35b202b2e57c76cc65fa8bcf33248700dfe1beb1bb18001547563a4d5acd086"
---
# Enum ArchitectureFamily

Coarse architecture family; the exact description is architectureText.

Id `enum:ArchitectureFamily` · module [D14](../modules/D14.md) · 10 values · used by 1 fields · raw SDL [sdl:ArchitectureFamily](../sdl/ArchitectureFamily.graphql)

## Values (10)

| value | description |
| --- | --- |
| `TRANSFORMER_ENCODER` |  |
| `TRANSFORMER_DECODER` |  |
| `PAIRFORMER_OR_EVOFORMER` |  |
| `DIFFUSION` |  |
| `FLOW_MATCHING` |  |
| `STATE_SPACE_OR_HYBRID` |  |
| `GRAPH_NEURAL_NETWORK` |  |
| `VARIATIONAL_AUTOENCODER` |  |
| `LLM_WITH_TOOLS` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [ModelVersion](../nodes/ModelVersion.md).`architectureFamily`
