---
id: "enum:ReportSectionKind"
kind: "enum"
module: "D10"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D10.graphql#L56-L74"]
aliases: ["report section kind"]
capabilities: ["get"]
cardDigest: "sha256:f95d781429f37287abe46baeab652f050b9808c38072edeeaa5be41439fea76a"
---
# Enum ReportSectionKind

Section of a report skeleton (packets/D10/report-skeletons.md). One skeleton = an ordered subset of these values.

Id `enum:ReportSectionKind` · module [D10](../modules/D10.md) · 17 values · used by 1 fields · raw SDL [sdl:ReportSectionKind](../sdl/ReportSectionKind.graphql)

## Values (17)

| value | description |
| --- | --- |
| `SCOPE` |  |
| `IDENTITY` |  |
| `USES_BY_TARGET` |  |
| `EVIDENCE_FOR` |  |
| `EVIDENCE_AGAINST` |  |
| `HARMS_AND_AVOIDANCE` |  |
| `INTERACTIONS` |  |
| `CRITERIA` |  |
| `OPTIONS` |  |
| `PRODUCTS_AND_QUALITY` |  |
| `PROTOCOL_STEP` |  |
| `CLAIM_UNDER_TEST` |  |
| `VERDICT` |  |
| `MISSING_OR_DISPUTED` |  |
| `INTERESTS` |  |
| `OPEN_QUESTIONS` |  |
| `CHANGES` |  |

Any value not listed here is not allowed in this release.

## Used by

- [ReportItem](../nodes/ReportItem.md).`sectionKind`
