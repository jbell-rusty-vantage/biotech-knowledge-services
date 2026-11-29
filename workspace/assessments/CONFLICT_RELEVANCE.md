---
id: "asmt:CONFLICT_RELEVANCE"
kind: "assessment"
module: null
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/assessments.yaml#CONFLICT_RELEVANCE"]
aliases: ["conflict relevance","d4.test-and-sell","d7.conflict-relevance","d8.record-date-conflict"]
capabilities: ["get","propose:assessment.record"]
cardDigest: "sha256:c0d75cbb62c85678e3c7a61a8cbed999cdb7c2bb94c01d387228b499b00570f9"
---
# Assessment kind CONFLICT_RELEVANCE

An Assessment is a kernel record (`node:Assessment`) that judges its subjects through `ASSESSES` and cites evidence through `HAS_EVIDENCE`; `kind` is **CONFLICT_RELEVANCE**, `subkind` one of the 3 registered values below. See [Assessment](../nodes/Assessment.md) and [ASSESSES](../relationships/ASSESSES.md).

## Subkinds (3)

| subkind | registrar | status | conclusion codes | facets | admissible subjects | method versions |
| --- | --- | --- | --- | --- | --- | --- |
| `D4.test-and-sell` | D4 | alias-of:CONFLICT_RELEVANCE/D7.conflict-relevance | `DIRECT`, `INDIRECT`, `NOT_RELEVANT`, `UNDETERMINED` |  | [LabTest](../nodes/LabTest.md), [Organization](../nodes/Organization.md), [ReferenceIntervalVersion](../nodes/ReferenceIntervalVersion.md) | d4-test-and-sell/0.1 (fixture) |
| `D7.conflict-relevance` | D7 | registered | `DIRECT`, `INDIRECT`, `NOT_RELEVANT`, `UNDETERMINED` | completeness=; disclosureFinding=DISCLOSED_ELSEWHERE\|DISCLOSED_ELSEWHERE_AT_TIME\|DISCLOSED_E…; disclosurePlacement=AUDIBLE\|CAPTION_OR_DESCRIPTION\|ON_SCREEN\|PAPER_COI\|PLATFORM…; relevanceBasis=COMPETITOR\|SAME_BRAND\|SAME_ORGANIZATION\|SAME_PRODUCT\|SAME_P…; temporalOverlap=DISJOINT\|OVERLAPS\|UNKNOWN | [Claim](../nodes/Claim.md), [Organization](../nodes/Organization.md), [Person](../nodes/Person.md) |  |
| `D8.record-date-conflict` | D8 | registered |  |  |  |  |

## Admissible subjects across subkinds

[Claim](../nodes/Claim.md), [LabTest](../nodes/LabTest.md), [Organization](../nodes/Organization.md), [Person](../nodes/Person.md), [ReferenceIntervalVersion](../nodes/ReferenceIntervalVersion.md)

## Source definition

- `release:vocabularies/assessments.yaml#CONFLICT_RELEVANCE`
