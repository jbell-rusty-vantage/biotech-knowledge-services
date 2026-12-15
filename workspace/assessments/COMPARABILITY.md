---
id: "asmt:COMPARABILITY"
kind: "assessment"
module: null
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/assessments.yaml#COMPARABILITY"]
aliases: ["comparability","d4.comparability"]
capabilities: ["get","propose:assessment.record"]
cardDigest: "sha256:2bc2d854a3d8db3e10236b3a36e686a74886b704572b44814279778d4dee7eab"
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
