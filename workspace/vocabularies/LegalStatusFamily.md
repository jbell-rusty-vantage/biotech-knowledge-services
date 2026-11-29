---
id: "enum:LegalStatusFamily"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D8.graphql#L217-L221"]
aliases: ["legal status family"]
capabilities: ["get"]
cardDigest: "sha256:8b9c618c90fedd38c0fbd920460979bd11020751b85214381db5764b2af8da1b"
---
# Enum LegalStatusFamily

Family of a LegalStatusKind: market access (may it be sold, as what), exclusivity (who else may rely on the data or sell), IP right (patent and claim standing).

Id `enum:LegalStatusFamily` · module [D8](../modules/D8.md) · 3 values · used by 1 fields · raw SDL [sdl:LegalStatusFamily](../sdl/LegalStatusFamily.graphql)

## Values (3)

| value | description |
| --- | --- |
| `MARKET_ACCESS` |  |
| `EXCLUSIVITY` |  |
| `IP_RIGHT` |  |

Any value not listed here is not allowed in this release.

## Used by

- [LegalStatus](../nodes/LegalStatus.md).`statusFamily`
