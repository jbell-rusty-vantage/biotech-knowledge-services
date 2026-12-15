---
id: "enum:StepKind"
kind: "enum"
module: "D5"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D5.graphql#L75-L89"]
aliases: ["step kind"]
capabilities: ["get"]
cardDigest: "sha256:5bf038c7444d25af3c0515fe8e23c5a3ed3e7774fe7ce77465957235334842ad"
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
