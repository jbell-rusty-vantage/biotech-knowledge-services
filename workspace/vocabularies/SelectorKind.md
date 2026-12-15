---
id: "enum:SelectorKind"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L387-L401"]
aliases: ["selector kind"]
capabilities: ["get"]
cardDigest: "sha256:da370e95105a96fe679d1ac0a798ec3b8816626629f83009be5633384dda05ed"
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
