---
id: "enum:AlgorithmVersionBasis"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D4.graphql#L213-L219"]
aliases: ["algorithm version basis"]
capabilities: ["get"]
cardDigest: "sha256:dc909faedfbb151781fa9108fad8d03a3930b1ea6a4a98914f079a956e2632ec"
---
# Enum AlgorithmVersionBasis

Pinned AlgorithmVersionBasis plus CHANGE_EVENT_UNLABELED (a vendor-announced change with no version label, pinned by its change date).

Id `enum:AlgorithmVersionBasis` · module [D4](../modules/D4.md) · 5 values · used by 2 fields · raw SDL [sdl:AlgorithmVersionBasis](../sdl/AlgorithmVersionBasis.graphql)

## Values (5)

| value | description |
| --- | --- |
| `VENDOR_VERSION_STRING` |  |
| `PUBLICATION_VERSION` |  |
| `SERVICE_ENDPOINT_UNVERSIONED` |  |
| `CHANGE_EVENT_UNLABELED` |  |
| `UNKNOWN` |  |

Any value not listed here is not allowed in this release.

## Used by

- [AlgorithmVersion](../nodes/AlgorithmVersion.md).`versionBasis`
- [ModelVersion](../nodes/ModelVersion.md).`versionBasis`
