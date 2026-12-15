---
id: "enum:DataAccessMode"
kind: "enum"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D14.graphql#L341-L351"]
aliases: ["data access mode"]
capabilities: ["get"]
cardDigest: "sha256:821ccdbb87a4804685f58e3bf040f50e25862a0ba1d5e2e7dedc7ffee7a2de36"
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
