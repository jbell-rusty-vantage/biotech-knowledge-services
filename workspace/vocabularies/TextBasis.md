---
id: "enum:TextBasis"
kind: "enum"
module: "D9"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D9.graphql#L117-L128"]
aliases: ["text basis"]
capabilities: ["get"]
cardDigest: "sha256:fecf82650ece0b7b1c0ea49f4661f93f0934ecd37712509b1da1c56a9e89a99d"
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
