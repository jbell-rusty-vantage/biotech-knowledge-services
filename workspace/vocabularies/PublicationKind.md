---
id: "enum:PublicationKind"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D3.graphql#L318-L331"]
aliases: ["publication kind"]
capabilities: ["get"]
cardDigest: "sha256:68e29d99000d5c4e428adcdee9cdf4702be951a12ffcdc0f084a82ba1387e153"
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
