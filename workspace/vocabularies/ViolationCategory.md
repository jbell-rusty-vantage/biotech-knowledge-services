---
id: "enum:ViolationCategory"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D8.graphql#L150-L164"]
aliases: ["violation category"]
capabilities: ["get"]
cardDigest: "sha256:4678893cec2d3b4801d1904c40567e854d1678748a623835e06bbeb4e4f258eb"
---
# Enum ViolationCategory

Violation category cited by an enforcement record (warning letter, recall, import alert).

Id `enum:ViolationCategory` · module [D8](../modules/D8.md) · 13 values · used by 1 fields · raw SDL [sdl:ViolationCategory](../sdl/ViolationCategory.graphql)

## Values (13)

| value | description |
| --- | --- |
| `UNAPPROVED_NEW_DRUG_CLAIMS` |  |
| `MISBRANDING` |  |
| `CGMP_DIETARY_SUPPLEMENT` |  |
| `CGMP_DRUG` |  |
| `UNDECLARED_ALLERGEN` |  |
| `CONTAMINANT` |  |
| `UNDECLARED_DRUG_INGREDIENT` |  |
| `POTENCY_OR_LABEL_CLAIM` |  |
| `NDI_NOT_NOTIFIED` |  |
| `EXCLUDED_ARTICLE` |  |
| `COMPOUNDING_INELIGIBLE_SUBSTANCE` |  |
| `STERILITY` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [RegulatoryRecord](../nodes/RegulatoryRecord.md).`violationCategories`
