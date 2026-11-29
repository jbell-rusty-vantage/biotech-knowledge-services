---
id: "enum:AlgorithmRealization"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D4.graphql#L205-L210"]
aliases: ["algorithm realization"]
capabilities: ["get"]
cardDigest: "sha256:781bcc6aeabdbfbf614e632773013a796bf4788af50e09801306e981ac111d2e"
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
