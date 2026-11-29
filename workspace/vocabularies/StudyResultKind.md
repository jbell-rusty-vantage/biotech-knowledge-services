---
id: "enum:StudyResultKind"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D3.graphql#L222-L237"]
aliases: ["study result kind"]
capabilities: ["get"]
cardDigest: "sha256:2429285ca43742c4c4ae7ffaf843dbc73dab9feedbf2af9635060db8c946fa6d"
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
