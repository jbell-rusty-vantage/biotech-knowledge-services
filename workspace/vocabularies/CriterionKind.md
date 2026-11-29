---
id: "enum:CriterionKind"
kind: "enum"
module: "D10"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D10.graphql#L34-L39"]
aliases: ["criterion kind"]
capabilities: ["get"]
cardDigest: "sha256:f188953d111f2614ca713d9ece45ecd22fb6e759e39f09c924c486c2ada30e7d"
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
