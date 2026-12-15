---
id: "enum:AwardInstrument"
kind: "enum"
module: "D7"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D7.graphql#L270-L281"]
aliases: ["award instrument"]
capabilities: ["get"]
cardDigest: "sha256:e931df0b0b298e22169e3decbb5c063c599b73e59b5199b3c9dc3bb65e864ba7"
---
# Enum AwardInstrument

Funding instrument of an Award (ARPA-H programmes are contracts, NIH projects are grants, a company 'grant' to a lab may be a sponsored research agreement).

Id `enum:AwardInstrument` · module [D7](../modules/D7.md) · 10 values · used by 1 fields · raw SDL [sdl:AwardInstrument](../sdl/AwardInstrument.graphql)

## Values (10)

| value | description |
| --- | --- |
| `GRANT` |  |
| `CONTRACT` |  |
| `COOPERATIVE_AGREEMENT` |  |
| `OTHER_TRANSACTION` |  |
| `SPONSORED_RESEARCH_AGREEMENT` |  |
| `FELLOWSHIP` |  |
| `PRIZE` |  |
| `PHILANTHROPIC_GIFT` |  |
| `IN_KIND` |  |
| `UNSPECIFIED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Award](../nodes/Award.md).`instrument`
