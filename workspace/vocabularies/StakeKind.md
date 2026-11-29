---
id: "enum:StakeKind"
kind: "enum"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D7.graphql#L196-L203"]
aliases: ["stake kind"]
capabilities: ["get"]
cardDigest: "sha256:6e1b1fb1103dc876c1735c9500339be2954a7b3bd440388a3bb7b84f164cb16d"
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
