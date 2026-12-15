---
id: "enum:AssessmentKind"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L454-L472"]
aliases: ["assessment kind"]
capabilities: ["get"]
cardDigest: "sha256:d2987b998a37894d4199fe2786994b689724847c43567b50529e19871f361cb4"
---
# Enum AssessmentKind

Kind of Assessment. Domains request new values through their 11-open-questions.md; additions are additive kernel changes.

Id `enum:AssessmentKind` · module [K](../modules/K.md) · 16 values · used by 1 fields · raw SDL [sdl:AssessmentKind](../sdl/AssessmentKind.graphql)

## Values (16)

| value | description |
| --- | --- |
| `VETTING` |  |
| `INSIGHT` |  |
| `EVIDENCE_SYNTHESIS` |  |
| `SAFETY_SIGNAL` |  |
| `APPLICABILITY` |  |
| `QUALITY` |  |
| `RESOLUTION` |  |
| `EQUIVALENCE` |  |
| `SOURCE_AUTHORITY` |  |
| `RETELLING_FIDELITY` |  |
| `CONFLICT_RELEVANCE` |  |
| `COMPARABILITY` |  |
| `EVENT_IMPACT` |  |
| `BREAKTHROUGH_JUDGMENT` |  |
| `AI_CONTRIBUTION` | Whether located evidence supports a stated computational contribution stage (D14 DESIGNED_WITH_MODEL support gate, PR-14; biotech-schema-v2.3.0, R-BC1). |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Assessment](../nodes/Assessment.md).`assessmentKind`
