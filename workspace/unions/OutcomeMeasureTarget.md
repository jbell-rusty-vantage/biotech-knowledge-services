---
id: "union:OutcomeMeasureTarget"
kind: "union"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D3.graphql#L401-L401"]
aliases: ["outcome measure target"]
capabilities: ["get","neighbors"]
cardDigest: "sha256:81017d29f97f4fbaae767cb161d7bc3299b27d85ff8ea08ba73750163158b5a8"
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
