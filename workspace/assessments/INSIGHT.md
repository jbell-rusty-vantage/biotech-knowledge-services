---
id: "asmt:INSIGHT"
kind: "assessment"
module: null
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/assessments.yaml#INSIGHT"]
aliases: ["insight","d13.breakthrough-judgment","d13.event-impact","d13.hypothesis-disconfirmation","d13.press-language-check","d7.undisclosed-tie-lead"]
capabilities: ["get","propose:assessment.record"]
cardDigest: "sha256:c2e6a5c13b729a39d3913ff3d73b0e03727580be044e6a44f577e09954b49059"
---
# Assessment kind INSIGHT

An Assessment is a kernel record (`node:Assessment`) that judges its subjects through `ASSESSES` and cites evidence through `HAS_EVIDENCE`; `kind` is **INSIGHT**, `subkind` one of the 5 registered values below. See [Assessment](../nodes/Assessment.md) and [ASSESSES](../relationships/ASSESSES.md).

## Subkinds (5)

| subkind | registrar | status | conclusion codes | facets | admissible subjects | method versions |
| --- | --- | --- | --- | --- | --- | --- |
| `D13.breakthrough-judgment` | D13 | registered |  |  |  |  |
| `D13.event-impact` | D13 | registered |  |  |  |  |
| `D13.hypothesis-disconfirmation` | D13 | requested |  |  |  |  |
| `D13.press-language-check` | D13 | requested |  |  |  |  |
| `D7.undisclosed-tie-lead` | D7 | registered |  |  |  | d7-tie-leads/v1 |

## Admissible subjects across subkinds

(none)

## Source definition

- `release:vocabularies/assessments.yaml#INSIGHT`
