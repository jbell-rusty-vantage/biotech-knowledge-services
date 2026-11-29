---
id: "enum:RunSealKind"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L519-L523"]
aliases: ["run seal kind"]
capabilities: ["get"]
cardDigest: "sha256:4a21cbb8f0c981a0d08050e381ee2516b53caeb8fa46caacb147c4aa304e3e22"
---
# Enum RunSealKind

Which sealed snapshot of one Knowledge Services run an Activity references (R-SV10). The verification snapshot seals the run manifest; a decision or admission snapshot is a successor manifest in the same run lineage that references the prior seal. Seals never contain one another.

Id `enum:RunSealKind` · module [K](../modules/K.md) · 3 values · used by 1 fields · raw SDL [sdl:RunSealKind](../sdl/RunSealKind.graphql)

## Values (3)

| value | description |
| --- | --- |
| `VERIFICATION_SNAPSHOT` |  |
| `DECISION_SNAPSHOT` |  |
| `ADMISSION_SNAPSHOT` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Activity](../nodes/Activity.md).`runSealKind`
