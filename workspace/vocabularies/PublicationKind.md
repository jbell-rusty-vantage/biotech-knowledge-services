---
id: "enum:PublicationKind"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D3.graphql#L312-L325"]
aliases: ["publication kind"]
capabilities: ["get"]
cardDigest: "sha256:1fea11cbfce3c91f100eadbe5be29debba5f6b6c6afd4386edc141abc3d69015"
---
# Enum PublicationKind

Kind of scholarly work. Notices are their own Publications; the revision they make is REVISES.

Id `enum:PublicationKind` · module [D3](../modules/D3.md) · 12 values · used by 1 fields · raw SDL [sdl:PublicationKind](../sdl/PublicationKind.graphql)

## Values (12)

| value | description |
| --- | --- |
| `ARTICLE` |  |
| `PREPRINT` |  |
| `SYSTEMATIC_REVIEW` |  |
| `PROTOCOL` |  |
| `ANALYSIS_PLAN` |  |
| `CONFERENCE_ABSTRACT` |  |
| `CORRECTION_NOTICE` |  |
| `RETRACTION_NOTICE` |  |
| `EXPRESSION_OF_CONCERN` |  |
| `WITHDRAWAL_NOTICE` |  |
| `COMMENT` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Publication](../nodes/Publication.md).`publicationKind`
