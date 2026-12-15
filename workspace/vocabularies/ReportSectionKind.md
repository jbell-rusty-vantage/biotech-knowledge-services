---
id: "enum:ReportSectionKind"
kind: "enum"
module: "D10"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D10.graphql#L56-L74"]
aliases: ["report section kind"]
capabilities: ["get"]
cardDigest: "sha256:2834962044c8010d14f00836932711705afd22cf2d90a41f756897b0147c8094"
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
