---
id: "enum:StakeBand"
kind: "enum"
module: "D7"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D7.graphql#L206-L214"]
aliases: ["stake band"]
capabilities: ["get"]
cardDigest: "sha256:e7a3d502f70b89af530a0a344310986a7155a44f1d7b565c23f76425ec605f0b"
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
