---
id: "enum:CadenceUnit"
kind: "enum"
module: "D5"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D5.graphql#L125-L131"]
aliases: ["cadence unit"]
capabilities: ["get"]
cardDigest: "sha256:32aa374ac6bb5e127a5ad7164dd1692121d7f29690b8b0863e50bbac8df31d86"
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
