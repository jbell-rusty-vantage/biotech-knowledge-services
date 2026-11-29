---
id: "enum:SourceRevisionKind"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L421-L430"]
aliases: ["source revision kind"]
capabilities: ["get"]
cardDigest: "sha256:13ad5db9c027efa121412d2693cfecfdc5e48119ef6cd8163f2ee173ce5d534f"
---
# Enum SourceRevisionKind

Publisher revision kind: the one revision vocabulary (R-44). Types SourceSnapshot.revisionKind (capture cache), the valueString of HAS_REVISION_STATUS Assertions, D3 REVISES revisionKind and the D3 Publication.revisionStatus cache (null = none known).

Id `enum:SourceRevisionKind` · module [K](../modules/K.md) · 8 values · used by 3 fields · raw SDL [sdl:SourceRevisionKind](../sdl/SourceRevisionKind.graphql)

## Values (8)

| value | description |
| --- | --- |
| `ERRATUM` |  |
| `RETRACTION` |  |
| `EXPRESSION_OF_CONCERN` |  |
| `CORRECTED_AND_REPUBLISHED` |  |
| `NEW_VERSION` |  |
| `SILENT_CONTENT_CHANGE` |  |
| `WITHDRAWAL` |  |
| `REINSTATEMENT` |  |

Any value not listed here is not allowed in this release.

## Used by

- [SourceSnapshot](../nodes/SourceSnapshot.md).`revisionKind`
- `RevisionEdgeProperties`.`revisionKind`
- [Publication](../nodes/Publication.md).`revisionStatus`
