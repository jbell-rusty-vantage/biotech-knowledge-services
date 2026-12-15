---
id: "enum:TextBasis"
kind: "enum"
module: "D9"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D9.graphql#L117-L128"]
aliases: ["text basis"]
capabilities: ["get"]
cardDigest: "sha256:c0298b5219b54bb33c26eea835c0f35538c70c3cda6b3132fa337acd129b9dc6"
---
# Enum TextBasis

Where the text of a chunk came from; decides how far a quote from it can be trusted before verification.

Id `enum:TextBasis` · module [D9](../modules/D9.md) · 10 values · used by 1 fields · raw SDL [sdl:TextBasis](../sdl/TextBasis.graphql)

## Values (10)

| value | description |
| --- | --- |
| `PUBLISHER_TRANSCRIPT` |  |
| `PUBLISHER_CAPTIONS` |  |
| `AUTO_CAPTIONS` |  |
| `ASR` |  |
| `OCR` |  |
| `HTML_EXTRACT` |  |
| `PDF_TEXT_LAYER` |  |
| `JATS_XML` |  |
| `API_TEXT` |  |
| `MANUAL` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Chunk](../nodes/Chunk.md).`textBasis`
