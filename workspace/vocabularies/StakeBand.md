---
id: "enum:StakeBand"
kind: "enum"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D7.graphql#L206-L214"]
aliases: ["stake band"]
capabilities: ["get"]
cardDigest: "sha256:2a929a9449fe176282fe54b71554777fb3ca9cfb33370c13f155bd11729a10c1"
---
# Enum StakeBand

Statutory band or disclosure threshold when the source gives no number (UK PSC bands; SEC 5 % table and 10 % owner thresholds).

Id `enum:StakeBand` · module [D7](../modules/D7.md) · 7 values · used by 1 fields · raw SDL [sdl:StakeBand](../sdl/StakeBand.graphql)

## Values (7)

| value | description |
| --- | --- |
| `OVER_25_TO_50` |  |
| `OVER_50_TO_75` |  |
| `OVER_75` |  |
| `AT_LEAST_5` |  |
| `AT_LEAST_10` |  |
| `BELOW_DISCLOSURE_THRESHOLD` |  |
| `UNSTATED` |  |

Any value not listed here is not allowed in this release.

## Used by

- `StakeEdgeProperties`.`stakeBand`
