---
id: "enum:AwardInstrument"
kind: "enum"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D7.graphql#L270-L281"]
aliases: ["award instrument"]
capabilities: ["get"]
cardDigest: "sha256:07fbde5a2a6aeee7d6dc43bb41936de65182ab1456bf22915bf75ad36d263f1a"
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
