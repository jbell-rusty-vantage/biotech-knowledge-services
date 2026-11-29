---
id: "asmt:COMPARABILITY"
kind: "assessment"
module: null
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/assessments.yaml#COMPARABILITY"]
aliases: ["comparability","d4.comparability"]
capabilities: ["get","propose:assessment.record"]
cardDigest: "sha256:3c6fb081a69207d701aed29291becfbdb7ac9b406407a9849311ea81bf3fed54"
---
# Assessment kind COMPARABILITY

An Assessment is a kernel record (`node:Assessment`) that judges its subjects through `ASSESSES` and cites evidence through `HAS_EVIDENCE`; `kind` is **COMPARABILITY**, `subkind` one of the 1 registered values below. See [Assessment](../nodes/Assessment.md) and [ASSESSES](../relationships/ASSESSES.md).

## Subkinds (1)

| subkind | registrar | status | conclusion codes | facets | admissible subjects | method versions |
| --- | --- | --- | --- | --- | --- | --- |
| `D4.comparability` | D4 | registered | `COMPARABLE`, `COMPARABLE_WITH_CONVERSION`, `NOT_COMPARABLE`, `UNKNOWN` |  |  | d4-comparability/0.1 (fixture) |

## Admissible subjects across subkinds

(none)

## Source definition

- `release:vocabularies/assessments.yaml#COMPARABILITY`
