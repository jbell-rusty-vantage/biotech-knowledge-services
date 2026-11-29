---
id: "enum:RepublicationKind"
kind: "enum"
module: "D9"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D9.graphql#L85-L92"]
aliases: ["republication kind"]
capabilities: ["get"]
cardDigest: "sha256:6fab2a219415c2a873807dc7b050fed0311878e8dccc42de42eb033bfe18258e"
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
