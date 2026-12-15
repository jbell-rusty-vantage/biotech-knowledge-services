---
id: "enum:StakeKind"
kind: "enum"
module: "D7"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D7.graphql#L196-L203"]
aliases: ["stake kind"]
capabilities: ["get"]
cardDigest: "sha256:6d864a3dedb0e6f894d4cec4fd8d716ac31079987d9f7449cff61075c7c8e10c"
---
# Enum StakeKind

Kind of holding on HOLDS_STAKE. INVESTOR_UNSPECIFIED keeps 'investor' (no instrument stated) apart from EQUITY (pinned rule: INVESTED_IN does not imply HOLDS_EQUITY_IN).

Id `enum:StakeKind` · module [D7](../modules/D7.md) · 6 values · used by 1 fields · raw SDL [sdl:StakeKind](../sdl/StakeKind.graphql)

## Values (6)

| value | description |
| --- | --- |
| `EQUITY` |  |
| `INVESTOR_UNSPECIFIED` |  |
| `OPTIONS_OR_WARRANTS` |  |
| `CONVERTIBLE_OR_SAFE` |  |
| `LIMITED_PARTNER_INTEREST` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- `StakeEdgeProperties`.`stakeKind`
