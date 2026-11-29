---
id: "enum:AssociationKind"
kind: "enum"
module: "D10"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D10.graphql#L86-L92"]
aliases: ["association kind"]
capabilities: ["get"]
cardDigest: "sha256:e05dc1fd9ab90e7d6ce3fa86af08a3a9751765fc4be90778b11641ec73bdbb19"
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
