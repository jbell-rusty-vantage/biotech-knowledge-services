---
id: "enum:UseConstraintKind"
kind: "enum"
module: "D5"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D5.graphql#L192-L205"]
aliases: ["use constraint kind"]
capabilities: ["get"]
cardDigest: "sha256:4b2d2a2c2c991f7dec259166ee38a49b650c5b23a5ea24ef91c294f8a4e05b8b"
---
# Enum UseConstraintKind

What kind of scoped use concern a UseConstraint identity is.

Id `enum:UseConstraintKind` · module [D5](../modules/D5.md) · 6 values · used by 1 fields · raw SDL [sdl:UseConstraintKind](../sdl/UseConstraintKind.graphql)

## Values (6)

| value | description |
| --- | --- |
| `CONDITION` | Use of S when a D2 Condition is present (contraindication, warning). |
| `POPULATION` | Use of S in a population (pregnant, under 18, pre-surgery). |
| `INTERACTION` | Use of S together with a co-exposure (drug, supplement, food, practice). |
| `DOSE_LIMIT` | Use of S above a dose band (upper limit, monograph maximum). |
| `ROUTE_OR_FORM` | Use of S by a route or in a form. |
| `TIMING` | Use of S at a time or with a separation window (`timingWindow`). |

Any value not listed here is not allowed in this release.

## Used by

- [UseConstraint](../nodes/UseConstraint.md).`constraintKind`
