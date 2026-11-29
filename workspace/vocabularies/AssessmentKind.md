---
id: "enum:AssessmentKind"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L454-L472"]
aliases: ["assessment kind"]
capabilities: ["get"]
cardDigest: "sha256:49035b356777e6a59b90f29e87be89872859d8343ccf50aad56c9a258b0fc940"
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
