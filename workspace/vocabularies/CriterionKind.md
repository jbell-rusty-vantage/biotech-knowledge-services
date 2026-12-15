---
id: "enum:CriterionKind"
kind: "enum"
module: "D10"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D10.graphql#L34-L39"]
aliases: ["criterion kind"]
capabilities: ["get"]
cardDigest: "sha256:de2c7ff55ffcac093d4767d887b465452bace3134d0f2bc1338a2fcee309da12"
---
# Enum CriterionKind

Role of a DecisionCriterion in a ranking method (directive 3.5). BLOCK removes an option with a reason (rank null) instead of lowering its score (CQ-RC-06).

Id `enum:CriterionKind` · module [D10](../modules/D10.md) · 4 values · used by 1 fields · raw SDL [sdl:CriterionKind](../sdl/CriterionKind.graphql)

## Values (4)

| value | description |
| --- | --- |
| `SCORE` |  |
| `BLOCK` |  |
| `FILTER` |  |
| `TIEBREAK` |  |

Any value not listed here is not allowed in this release.

## Used by

- [DecisionCriterion](../nodes/DecisionCriterion.md).`criterionKind`
