---
id: "enum:AssociationKind"
kind: "enum"
module: "D10"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D10.graphql#L86-L92"]
aliases: ["association kind"]
capabilities: ["get"]
cardDigest: "sha256:341dfb39bac90a91600b88c40637f28546b5de9d9b6153c222dd9b132d2c907d"
---
# Enum AssociationKind

Kind of materialized association (PLAN 6.1, directive 3.6). External scores (Open Targets, FAERS signals, third-party rankings) are not Associations: they are captured as Assertions by their producer.

Id `enum:AssociationKind` · module [D10](../modules/D10.md) · 5 values · used by 1 fields · raw SDL [sdl:AssociationKind](../sdl/AssociationKind.graphql)

## Values (5)

| value | description |
| --- | --- |
| `EVIDENCE_AGGREGATE` |  |
| `SIGNAL_DISPROPORTIONALITY` |  |
| `CO_OCCURRENCE` |  |
| `SIMILARITY` |  |
| `LINK_PREDICTION` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Association](../nodes/Association.md).`associationKind`
