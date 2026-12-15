---
id: "enum:AlgorithmRealization"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D4.graphql#L205-L210"]
aliases: ["algorithm realization"]
capabilities: ["get"]
cardDigest: "sha256:f83b0456242e275f42881d3e2d75bdd3b47d939242b03cbb8f18829c5bd5c4ad"
---
# Enum AlgorithmRealization

Which realization of an algorithm family a version is.

Id `enum:AlgorithmRealization` · module [D4](../modules/D4.md) · 4 values · used by 1 fields · raw SDL [sdl:AlgorithmRealization](../sdl/AlgorithmRealization.graphql)

## Values (4)

| value | description |
| --- | --- |
| `PUBLICATION_REFERENCE` |  |
| `VENDOR_IMPLEMENTATION` |  |
| `DEVICE_SOFTWARE` |  |
| `SERVICE_ENDPOINT` |  |

Any value not listed here is not allowed in this release.

## Used by

- [AlgorithmVersion](../nodes/AlgorithmVersion.md).`realization`
