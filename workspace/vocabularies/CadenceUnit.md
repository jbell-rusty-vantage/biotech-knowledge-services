---
id: "enum:CadenceUnit"
kind: "enum"
module: "D5"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D5.graphql#L125-L131"]
aliases: ["cadence unit"]
capabilities: ["get"]
cardDigest: "sha256:d6211a153a065bab08108d6ef1c5c2b5eedb66b9e4535da9464d6c5561bed12d"
---
# Enum CadenceUnit

Period unit for occurrence ranges ('3-4 nights per week' = 3..4 per WEEK). Pinned CadenceUnit trimmed.

Id `enum:CadenceUnit` · module [D5](../modules/D5.md) · 5 values · used by 1 fields · raw SDL [sdl:CadenceUnit](../sdl/CadenceUnit.graphql)

## Values (5)

| value | description |
| --- | --- |
| `DAY` |  |
| `WEEK` |  |
| `MONTH` |  |
| `YEAR` |  |
| `CYCLE` |  |

Any value not listed here is not allowed in this release.

## Used by

- [ProtocolStep](../nodes/ProtocolStep.md).`occurrencePeriodUnit`
