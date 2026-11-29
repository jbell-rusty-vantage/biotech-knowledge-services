---
id: "enum:AlgorithmKind"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D4.graphql#L193-L202"]
aliases: ["algorithm kind"]
capabilities: ["get"]
cardDigest: "sha256:e1fac524b598033a65469c4b9e5697cb423ebd185fc7f9ae8d3534b6d5757b0f"
---
# Enum AlgorithmKind

Kind of algorithm (absorbs pinned Algorithm family kind and FirmwareVersion).

Id `enum:AlgorithmKind` · module [D4](../modules/D4.md) · 8 values · used by 1 fields · raw SDL [sdl:AlgorithmKind](../sdl/AlgorithmKind.graphql)

## Values (8)

| value | description |
| --- | --- |
| `EPIGENETIC_CLOCK` |  |
| `BLOOD_CHEMISTRY_CLOCK` |  |
| `GLYCAN_CLOCK` |  |
| `RISK_SCORE` |  |
| `WEARABLE_SCORE` |  |
| `SIGNAL_PROCESSING` |  |
| `FIRMWARE` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [AlgorithmVersion](../nodes/AlgorithmVersion.md).`algorithmKind`
