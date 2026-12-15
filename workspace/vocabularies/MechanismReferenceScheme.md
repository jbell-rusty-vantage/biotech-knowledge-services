---
id: "enum:MechanismReferenceScheme"
kind: "enum"
module: "D2"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D2.graphql#L52-L58"]
aliases: ["mechanism reference scheme"]
capabilities: ["get"]
cardDigest: "sha256:7be7bdcd3f83fb396049c9b0e5ba8d2393d991160495bc651182739325e3ec7e"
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
