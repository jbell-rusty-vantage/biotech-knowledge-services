---
id: "asmt:INSIGHT"
kind: "assessment"
module: null
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/assessments.yaml#INSIGHT"]
aliases: ["insight","d13.breakthrough-judgment","d13.event-impact","d13.hypothesis-disconfirmation","d13.press-language-check","d7.undisclosed-tie-lead"]
capabilities: ["get","propose:assessment.record"]
cardDigest: "sha256:4d0d7b8fee56c88d4ace19201cc43008ce28951121e29029098eceac0808879e"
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
