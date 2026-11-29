---
id: "enum:ViolationCategory"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D8.graphql#L150-L164"]
aliases: ["violation category"]
capabilities: ["get"]
cardDigest: "sha256:a67024e4551ba852ce7d5944c6b0d50bfd7fcab9c8e97c0d77ff55164a65d2d4"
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
