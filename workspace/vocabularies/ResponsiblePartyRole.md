---
id: "enum:ResponsiblePartyRole"
kind: "enum"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D6.graphql#L168-L176"]
aliases: ["responsible party role"]
capabilities: ["get"]
cardDigest: "sha256:934136bda8688d520bc147e7129563fb047caa778c46114a495aee385ad78b41"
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
