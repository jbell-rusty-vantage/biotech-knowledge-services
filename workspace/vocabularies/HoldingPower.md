---
id: "enum:HoldingPower"
kind: "enum"
module: "D7"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D7.graphql#L225-L230"]
aliases: ["holding power"]
capabilities: ["get"]
cardDigest: "sha256:f0b4c14559e567cf9b1c1832f54ce9df0cc201ce2206aba5e6ea128f121aba1e"
---
# Enum HoldingPower

Voting or dispositive power over a holding, as stated.

Id `enum:HoldingPower` · module [D7](../modules/D7.md) · 4 values · used by 2 fields · raw SDL [sdl:HoldingPower](../sdl/HoldingPower.graphql)

## Values (4)

| value | description |
| --- | --- |
| `SOLE` |  |
| `SHARED` |  |
| `NONE` |  |
| `UNSTATED` |  |

Any value not listed here is not allowed in this release.

## Used by

- `StakeEdgeProperties`.`votingPower`
- `StakeEdgeProperties`.`dispositivePower`
