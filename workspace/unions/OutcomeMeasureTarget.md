---
id: "union:OutcomeMeasureTarget"
kind: "union"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D3.graphql#L407-L407"]
aliases: ["outcome measure target"]
capabilities: ["get","neighbors"]
cardDigest: "sha256:4a28afb27251f53425d27d6eb61bcf73d862be6663b23b44e16bac10087c6890"
---
# Union OutcomeMeasureTarget

What an outcome definition measures: D4 metric or biomarker, D2 outcome (study-independent endpoint concept: all-cause mortality, lifespan, VO2max), D2 condition (incident disease and adverse-event terms).

Id `union:OutcomeMeasureTarget` · module [D3](../modules/D3.md) · 4 members · raw SDL [sdl:OutcomeMeasureTarget](../sdl/OutcomeMeasureTarget.graphql)

## Members

- [Metric](../nodes/Metric.md) — Purpose: the measurand or feature definition — what exactly a number is: LOINC 4548-4 (HbA1c mass fraction in blood), '…
- [Biomarker](../nodes/Biomarker.md) — Purpose: the biological referent a measurement is about (NAD+, glycated hemoglobin, IgG glycan profile, pace of biologi…
- [Outcome](../nodes/Outcome.md) — Purpose: a study-independent endpoint concept (lifespan, all-cause mortality, handgrip strength, VO2max, sleep quality)…
- [Condition](../nodes/Condition.md) — Purpose: a disease, syndrome, phenotype or risk state (conditionKind) that mechanisms are linked to and that other modu…

## Used by

- [OutcomeDefinition](../nodes/OutcomeDefinition.md).`measures`
