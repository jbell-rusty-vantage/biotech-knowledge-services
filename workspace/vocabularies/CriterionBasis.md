---
id: "enum:CriterionBasis"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D8.graphql#L256-L262"]
aliases: ["criterion basis"]
capabilities: ["get"]
cardDigest: "sha256:71fe24fcebecebefd862067380e28cb483d05e3f286f414217cbcac4490fc4c8"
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
