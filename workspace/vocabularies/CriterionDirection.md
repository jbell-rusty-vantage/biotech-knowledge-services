---
id: "enum:CriterionDirection"
kind: "enum"
module: "D10"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D10.graphql#L42-L47"]
aliases: ["criterion direction"]
capabilities: ["get"]
cardDigest: "sha256:16aa2795d92b27f765e4a2233a3decc9666272e7e4b118176a8959c212516655"
---
# Enum CriterionDirection

How a criterion's value orders options. NOT_ORDERED for BLOCK and FILTER criteria.

Id `enum:CriterionDirection` · module [D10](../modules/D10.md) · 4 values · used by 1 fields · raw SDL [sdl:CriterionDirection](../sdl/CriterionDirection.graphql)

## Values (4)

| value | description |
| --- | --- |
| `HIGHER_IS_BETTER` |  |
| `LOWER_IS_BETTER` |  |
| `WITHIN_RANGE` |  |
| `NOT_ORDERED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [DecisionCriterion](../nodes/DecisionCriterion.md).`direction`
