---
id: "enum:AdministrationRoute"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D3.graphql#L158-L173"]
aliases: ["administration route"]
capabilities: ["get"]
cardDigest: "sha256:3ac58255de951106755630b0afdc46f15abe09b23cb40d9adf4bace42f1cbde8"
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
