---
id: "enum:ComponentRole"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D3.graphql#L148-L155"]
aliases: ["component role"]
capabilities: ["get"]
cardDigest: "sha256:9a42399c9c1eb35161e072c4ef344e88b62da84d8b96b42ec81e6f399a7d6cb2"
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
