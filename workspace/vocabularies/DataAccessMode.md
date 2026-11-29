---
id: "enum:DataAccessMode"
kind: "enum"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D14.graphql#L341-L351"]
aliases: ["data access mode"]
capabilities: ["get"]
cardDigest: "sha256:6e88dc08514a7d066a0afab0cf56d11e67342a1ca29d6206f45fa2c294fbcddd"
---
# Enum DataAccessMode

Access mode of a data asset (latest observed).

Id `enum:DataAccessMode` · module [D14](../modules/D14.md) · 6 values · used by 1 fields · raw SDL [sdl:DataAccessMode](../sdl/DataAccessMode.graphql)

## Values (6)

| value | description |
| --- | --- |
| `PUBLIC_OPEN` | CC0, CC-BY or similar. |
| `PUBLIC_RESTRICTED` | Public by application (UK Biobank style). |
| `CONSORTIUM_FEDERATED` | Data stays with contributors; only parameters move (AISB federated OpenFold3, TuneLab). |
| `PROPRIETARY_LICENSED` |  |
| `PROPRIETARY_INTERNAL` |  |
| `NOT_REPORTED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [DataAssetVersion](../nodes/DataAssetVersion.md).`accessMode`
