---
id: "enum:ArchitectureFamily"
kind: "enum"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D14.graphql#L288-L299"]
aliases: ["architecture family"]
capabilities: ["get"]
cardDigest: "sha256:04fce184c64b9525079bd7c23faa5bf49d32405e6251114fc1944986062a575c"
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
