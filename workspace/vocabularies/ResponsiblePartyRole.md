---
id: "enum:ResponsiblePartyRole"
kind: "enum"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D6.graphql#L168-L176"]
aliases: ["responsible party role"]
capabilities: ["get"]
cardDigest: "sha256:4e8cf1ba816322d0688dddc3cb90666bb2a7c35c11810c1a5d35c2d5fcff47c4"
---
# Enum ResponsiblePartyRole

Role the label prints for the responsible party ('Distributed by', 'Manufactured for', ...).

Id `enum:ResponsiblePartyRole` · module [D6](../modules/D6.md) · 7 values · used by 1 fields · raw SDL [sdl:ResponsiblePartyRole](../sdl/ResponsiblePartyRole.graphql)

## Values (7)

| value | description |
| --- | --- |
| `MANUFACTURED_BY` |  |
| `MANUFACTURED_FOR` |  |
| `DISTRIBUTED_BY` |  |
| `PACKED_FOR` |  |
| `IMPORTED_BY` |  |
| `MARKETED_BY` |  |
| `UNSTATED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [LabelVersion](../nodes/LabelVersion.md).`responsiblePartyRole`
