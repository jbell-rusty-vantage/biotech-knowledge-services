---
id: "enum:UseConstraintKind"
kind: "enum"
module: "D5"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D5.graphql#L192-L205"]
aliases: ["use constraint kind"]
capabilities: ["get"]
cardDigest: "sha256:6d99b5aac06b94ef5df940b9f147cc924733fbf51ac44d5521f250d483a67d9f"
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
