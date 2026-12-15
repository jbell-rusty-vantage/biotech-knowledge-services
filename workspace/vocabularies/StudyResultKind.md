---
id: "enum:StudyResultKind"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D3.graphql#L224-L239"]
aliases: ["study result kind"]
capabilities: ["get"]
cardDigest: "sha256:e7496ea256a76c7f1ae82ea5db692d23653955939ababf32fc37b69decc2ea8c"
---
# Enum StudyResultKind

Effect measure or summary a result reports.

Id `enum:StudyResultKind` · module [D3](../modules/D3.md) · 14 values · used by 1 fields · raw SDL [sdl:StudyResultKind](../sdl/StudyResultKind.graphql)

## Values (14)

| value | description |
| --- | --- |
| `MEAN` |  |
| `MEDIAN` |  |
| `MEAN_DIFFERENCE` |  |
| `PERCENT_CHANGE` |  |
| `RATIO` |  |
| `RISK_RATIO` |  |
| `ODDS_RATIO` |  |
| `HAZARD_RATIO` |  |
| `RISK_DIFFERENCE` |  |
| `RATE` |  |
| `AREA_UNDER_CURVE` |  |
| `PROPORTION` |  |
| `ADVERSE_EVENT_COUNT` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [StudyResult](../nodes/StudyResult.md).`resultKind`
