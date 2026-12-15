---
id: "enum:RepublicationKind"
kind: "enum"
module: "D9"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D9.graphql#L85-L92"]
aliases: ["republication kind"]
capabilities: ["get"]
cardDigest: "sha256:9ff2aa2c903b4f229e98e9e05cacadb25665cca85354c972ef50ef5dd9e96ca5"
---
# Enum RepublicationKind

How a work re-publishes an earlier one (the link to the original is a predicate-only REPUBLISHES Assertion); null on an original.

Id `enum:RepublicationKind` · module [D9](../modules/D9.md) · 6 values · used by 1 fields · raw SDL [sdl:RepublicationKind](../sdl/RepublicationKind.graphql)

## Values (6)

| value | description |
| --- | --- |
| `RECUT` |  |
| `CLIP` |  |
| `REPOST` |  |
| `REUPLOAD` |  |
| `COMPILATION` |  |
| `TRANSLATION` |  |

Any value not listed here is not allowed in this release.

## Used by

- [MediaWork](../nodes/MediaWork.md).`republicationKind`
