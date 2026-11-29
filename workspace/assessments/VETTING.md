---
id: "asmt:VETTING"
kind: "assessment"
module: null
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/assessments.yaml#VETTING"]
aliases: ["vetting","d12.claim-threshold-comparison"]
capabilities: ["get","propose:assessment.record"]
cardDigest: "sha256:ee28c9b37743ee2110eb0c7dd8a63a4a10a748b23ea3574208adbf8181e25abf"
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
