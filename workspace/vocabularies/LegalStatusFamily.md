---
id: "enum:LegalStatusFamily"
kind: "enum"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D8.graphql#L217-L221"]
aliases: ["legal status family"]
capabilities: ["get"]
cardDigest: "sha256:e92145202b599713e045bd6ff7cecf13e917f8d0203fe8f5257013558c183505"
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
