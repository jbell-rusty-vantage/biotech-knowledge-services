---
id: "enum:AlgorithmKind"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D4.graphql#L193-L202"]
aliases: ["algorithm kind"]
capabilities: ["get"]
cardDigest: "sha256:0328171ea2867ea699f04555a6f22ecc4f0f1e5894b5f5e2455321d313ef6244"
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
