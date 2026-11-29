---
id: "enum:CollectionMode"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D4.graphql#L120-L130"]
aliases: ["collection mode"]
capabilities: ["get"]
cardDigest: "sha256:2ce63f55ea613f88c2e1222b80cc5e4f339c0cafbe147bb1be07aa95d170cffc"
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
