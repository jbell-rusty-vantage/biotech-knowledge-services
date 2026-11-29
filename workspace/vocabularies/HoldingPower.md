---
id: "enum:HoldingPower"
kind: "enum"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D7.graphql#L225-L230"]
aliases: ["holding power"]
capabilities: ["get"]
cardDigest: "sha256:45b45f6ab70b350b2a68c170f61c2ca18c6ba93b639caf4b3afb84a459a7c756"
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
