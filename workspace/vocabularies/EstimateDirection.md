---
id: "enum:EstimateDirection"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D3.graphql#L274-L280"]
aliases: ["estimate direction"]
capabilities: ["get"]
cardDigest: "sha256:ef9fe952afac1a47abf8f7dd69362be51f35354d1979e0b50e2d68b4c7af1cb2"
---
# Enum EstimateDirection

Direction of the reported point estimate relative to the comparator arm (BETWEEN_ARM) or to baseline (WITHIN_ARM_CHANGE): ratios against 1, differences and changes against 0. Read off the stated estimate (no recomputation of significance); NO_CHANGE only when the estimate equals the null value; UNKNOWN when no estimate is stated. For an event-risk result kind (HAZARD_RATIO, RISK_RATIO, ODDS_RATIO, RISK_DIFFERENCE, RATE, PROPORTION, ADVERSE_EVENT_COUNT) on an outcome of measureKind CLINICAL_EVENT, SURVIVAL or ADVERSE_EVENT, INCREASED means more events on the intervention (the Q-D3-05 event-risk reading, d3-event-risk-reading/v1, applied at query time); for a survival time (MEAN / MEDIAN / PERCENT_CHANGE of lifespan) INCREASED means longer survival. Never a benefit / harm verdict (directive 3.2): that is a D3.result-interpretation Assessment (effectDirection) or a D5 target assertion. Replaces the pinned OutcomeDirection (IMPROVED / WORSENED).

Id `enum:EstimateDirection` · module [D3](../modules/D3.md) · 5 values · used by 2 fields · raw SDL [sdl:EstimateDirection](../sdl/EstimateDirection.graphql)

## Values (5)

| value | description |
| --- | --- |
| `INCREASED` |  |
| `DECREASED` |  |
| `NO_CHANGE` |  |
| `MIXED` |  |
| `UNKNOWN` |  |

Any value not listed here is not allowed in this release.

## Used by

- `MechanismProjectionProperties`.`direction`
- [StudyResult](../nodes/StudyResult.md).`direction`
