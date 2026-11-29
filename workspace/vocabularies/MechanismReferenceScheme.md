---
id: "enum:MechanismReferenceScheme"
kind: "enum"
module: "D2"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D2.graphql#L52-L58"]
aliases: ["mechanism reference scheme"]
capabilities: ["get"]
cardDigest: "sha256:cd3a387a573942ed5243289af141f6a6afe485414ac8f599ac34de09523cfc30"
---
# Enum MechanismReferenceScheme

Authority whose record a Mechanism mirrors; BELLLABS_CURATED for concepts with no single authority record.

Id `enum:MechanismReferenceScheme` · module [D2](../modules/D2.md) · 5 values · used by 2 fields · raw SDL [sdl:MechanismReferenceScheme](../sdl/MechanismReferenceScheme.graphql)

## Values (5)

| value | description |
| --- | --- |
| `REACTOME` |  |
| `GO` |  |
| `WIKIPATHWAYS` |  |
| `KEGG` |  |
| `BELLLABS_CURATED` |  |

Any value not listed here is not allowed in this release.

## Used by

- `MechanismReferenceProperties`.`referenceScheme`
- [Mechanism](../nodes/Mechanism.md).`referenceScheme`
