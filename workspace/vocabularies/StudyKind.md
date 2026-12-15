---
id: "enum:StudyKind"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D3.graphql#L48-L62"]
aliases: ["study kind"]
capabilities: ["get"]
cardDigest: "sha256:539e63a8acfdc13eece0aae57e0f719cc6e28854b64bb28000fc4d7038df95c2"
---
# Enum StudyKind

Design of a study (identity-level; per-version registry design fields live on RegistrationVersion). A systematic review or meta-analysis is a Study when it reports pooled results; its versions are Publications.

Id `enum:StudyKind` · module [D3](../modules/D3.md) · 13 values · used by 1 fields · raw SDL [sdl:StudyKind](../sdl/StudyKind.graphql)

## Values (13)

| value | description |
| --- | --- |
| `INTERVENTIONAL_RANDOMIZED` |  |
| `INTERVENTIONAL_NONRANDOMIZED` |  |
| `INTERVENTIONAL_SINGLE_GROUP` |  |
| `OBSERVATIONAL_COHORT` |  |
| `OBSERVATIONAL_CASE_CONTROL` |  |
| `CROSS_SECTIONAL` |  |
| `CASE_REPORT` |  |
| `CASE_SERIES` |  |
| `PRECLINICAL_IN_VIVO` |  |
| `PRECLINICAL_IN_VITRO` |  |
| `SYSTEMATIC_REVIEW` |  |
| `META_ANALYSIS` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Study](../nodes/Study.md).`studyKind`
