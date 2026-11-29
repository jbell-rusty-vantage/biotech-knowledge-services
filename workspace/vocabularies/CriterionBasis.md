---
id: "enum:CriterionBasis"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D8.graphql#L256-L262"]
aliases: ["criterion basis"]
capabilities: ["get"]
cardDigest: "sha256:cf830ef096844eed25db335b459d2180835ac682317599b8cdbd37c3674a614d"
---
# Enum CriterionBasis

Who set the criterion (pinned CriterionBasis kept).

Id `enum:CriterionBasis` · module [D8](../modules/D8.md) · 5 values · used by 1 fields · raw SDL [sdl:CriterionBasis](../sdl/CriterionBasis.graphql)

## Values (5)

| value | description |
| --- | --- |
| `INTERNAL` |  |
| `PHARMACOPEIAL` |  |
| `REGULATORY` |  |
| `CERTIFICATION_PROGRAM` |  |
| `NOT_STATED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [QualityResult](../nodes/QualityResult.md).`specBasis`
