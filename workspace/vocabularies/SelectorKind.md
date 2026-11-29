---
id: "enum:SelectorKind"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L387-L401"]
aliases: ["selector kind"]
capabilities: ["get"]
cardDigest: "sha256:787c25a596b87bd200c6b671b5d30dbb667b502ef4d4c4e460d12ef43d975184"
---
# Enum SelectorKind

verification.v1 selector kinds (VerificationSelectorKindSchema), one SourceLocator each.

Id `enum:SelectorKind` · module [K](../modules/K.md) · 13 values · used by 1 fields · raw SDL [sdl:SelectorKind](../sdl/SelectorKind.graphql)

## Values (13)

| value | description |
| --- | --- |
| `TEXT_QUOTE` |  |
| `CHARACTER_POSITION` |  |
| `MULTI_FRAGMENT_TEXT` |  |
| `JSON_POINTER` |  |
| `HTML` |  |
| `PDF_TEXT` |  |
| `BOUNDING_BOX` |  |
| `TABLE` |  |
| `MEDIA_TIMECODE` |  |
| `REPOSITORY` |  |
| `DATASET` |  |
| `API_RECORD` |  |
| `WHOLE_SNAPSHOT` |  |

Any value not listed here is not allowed in this release.

## Used by

- [SourceLocator](../nodes/SourceLocator.md).`selectorKind`
