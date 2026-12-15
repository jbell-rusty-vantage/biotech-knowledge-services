---
id: "enum:AdministrationRoute"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D3.graphql#L158-L173"]
aliases: ["administration route"]
capabilities: ["get"]
cardDigest: "sha256:7c8c936b966722ee91fe422372b3003e1b38c7b508cdd945d849d62be2ac04a3"
---
# Enum AdministrationRoute

Route of administration as stated. IN_MEDIUM: added to the culture medium (cell-free and in-vitro work; amount basis MEDIUM_CONCENTRATION, R-58).

Id `enum:AdministrationRoute` · module [D3](../modules/D3.md) · 14 values · used by 2 fields · raw SDL [sdl:AdministrationRoute](../sdl/AdministrationRoute.graphql)

## Values (14)

| value | description |
| --- | --- |
| `ORAL` |  |
| `SUBLINGUAL` |  |
| `DIETARY_ADMIXTURE` |  |
| `INTRAVENOUS` |  |
| `SUBCUTANEOUS` |  |
| `INTRAMUSCULAR` |  |
| `INTRAVITREAL` |  |
| `TOPICAL` |  |
| `INHALED` |  |
| `INTRANASAL` |  |
| `INTRAPERITONEAL` |  |
| `IN_MEDIUM` |  |
| `OTHER` |  |
| `NOT_REPORTED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [MechanismEvidenceContext](../nodes/MechanismEvidenceContext.md).`route`
- [InterventionComponent](../nodes/InterventionComponent.md).`route`
