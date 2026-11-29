---
id: "enum:CriterionDirection"
kind: "enum"
module: "D10"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D10.graphql#L42-L47"]
aliases: ["criterion direction"]
capabilities: ["get"]
cardDigest: "sha256:d9f980eea87e588ead5f0b94736d944bc9495412ca390af7094662a69f3d6191"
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
