---
id: "enum:RunSealKind"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L519-L523"]
aliases: ["run seal kind"]
capabilities: ["get"]
cardDigest: "sha256:e24a419ea38c5b49432bf21a9fed4e33f3e0b0e18e923659e3771ae61f1d557b"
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
