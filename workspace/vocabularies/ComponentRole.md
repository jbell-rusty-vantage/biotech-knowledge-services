---
id: "enum:ComponentRole"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D3.graphql#L148-L155"]
aliases: ["component role"]
capabilities: ["get"]
cardDigest: "sha256:f104f5e06a14d2cb8501a2d65e8128094270695ce2c8b0bdaef13e08311b1d0b"
---
# Enum ComponentRole

Role of one administered component inside an arm.

Id `enum:ComponentRole` · module [D3](../modules/D3.md) · 6 values · used by 1 fields · raw SDL [sdl:ComponentRole](../sdl/ComponentRole.graphql)

## Values (6)

| value | description |
| --- | --- |
| `ACTIVE` |  |
| `PLACEBO` |  |
| `ACTIVE_COMPARATOR` |  |
| `SHAM` |  |
| `BACKGROUND` |  |
| `CO_INTERVENTION` |  |

Any value not listed here is not allowed in this release.

## Used by

- [InterventionComponent](../nodes/InterventionComponent.md).`componentRole`
