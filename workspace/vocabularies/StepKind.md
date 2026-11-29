---
id: "enum:StepKind"
kind: "enum"
module: "D5"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D5.graphql#L75-L89"]
aliases: ["step kind"]
capabilities: ["get"]
cardDigest: "sha256:42a405878ff2570cd139c484ac0aff92bd53e346d624d1cd00949b4c673f6f83"
---
# Enum StepKind

What a protocol step asks for (pinned ProtocolStepType's 23 values collapsed to what questions filter on; the source word stays in stepKindRaw).

Id `enum:StepKind` · module [D5](../modules/D5.md) · 7 values · used by 1 fields · raw SDL [sdl:StepKind](../sdl/StepKind.graphql)

## Values (7)

| value | description |
| --- | --- |
| `TAKE` | Take or apply a substance or product (ingest, inject, apply, infuse; route in `route`). |
| `PRACTICE` | Do a practice (exercise, light exposure, sleep timing, fasting, eating). |
| `AVOID` | Avoid or limit a means, or avoid it in a population/condition; carries `statedLevel`; its caution Assertion yields STATES_CONSTRAINT (derived). |
| `MEASURE` | Measure or test something (absorbs pinned MeasurementPlan); STEP_USES points at the D4 Metric. |
| `REVIEW` | Review / stop / adjust rule (absorbs pinned ProtocolAdjustmentRule): threshold* and reviewAction. |
| `CONSULT` | Consult a clinician. |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [ProtocolStep](../nodes/ProtocolStep.md).`stepKind`
