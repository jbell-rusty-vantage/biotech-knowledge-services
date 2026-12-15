---
id: "enum:CollectionMode"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D4.graphql#L120-L130"]
aliases: ["collection mode"]
capabilities: ["get"]
cardDigest: "sha256:eeee84994704ceec4717b279154a00cf662edb4d610a2c6e29e0a0142f1eda4f"
---
# Enum CollectionMode

How the specimen is collected.

Id `enum:CollectionMode` · module [D4](../modules/D4.md) · 9 values · used by 1 fields · raw SDL [sdl:CollectionMode](../sdl/CollectionMode.graphql)

## Values (9)

| value | description |
| --- | --- |
| `VENIPUNCTURE` |  |
| `CAPILLARY_FINGERPRICK` |  |
| `DRIED_BLOOD_SPOT` |  |
| `SALIVA` |  |
| `BUCCAL_SWAB` |  |
| `URINE` |  |
| `STOOL` |  |
| `CONTINUOUS_SENSOR` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [LabTest](../nodes/LabTest.md).`collectionModes`
