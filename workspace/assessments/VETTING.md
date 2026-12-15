---
id: "asmt:VETTING"
kind: "assessment"
module: null
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/assessments.yaml#VETTING"]
aliases: ["vetting","d12.claim-threshold-comparison"]
capabilities: ["get","propose:assessment.record"]
cardDigest: "sha256:ce5aad8bab10733b28f7cfceab3f886438c116490183a055fad5b749b0672c78"
---
# Assessment kind VETTING

An Assessment is a kernel record (`node:Assessment`) that judges its subjects through `ASSESSES` and cites evidence through `HAS_EVIDENCE`; `kind` is **VETTING**, `subkind` one of the 1 registered values below. See [Assessment](../nodes/Assessment.md) and [ASSESSES](../relationships/ASSESSES.md).

## Subkinds (1)

| subkind | registrar | status | conclusion codes | facets | admissible subjects | method versions |
| --- | --- | --- | --- | --- | --- | --- |
| `D12.claim-threshold-comparison` | D12 | registered | `MET`, `NOT_COMPARABLE`, `NOT_MET` |  |  |  |

## Admissible subjects across subkinds

(none)

## Source definition

- `release:vocabularies/assessments.yaml#VETTING`
