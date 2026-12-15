---
id: "enum:SourceRevisionKind"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L421-L430"]
aliases: ["source revision kind"]
capabilities: ["get"]
cardDigest: "sha256:22002625ad6579bce72da72fce5f089008fcb7a90bed57b75d8a5a2564900a79"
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
