---
id: "enum:AlgorithmVersionBasis"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D4.graphql#L213-L219"]
aliases: ["algorithm version basis"]
capabilities: ["get"]
cardDigest: "sha256:64bb78f9d096f99d13b874125b2c461a649a27a414ad255a768cffe14bcb5a9a"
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
