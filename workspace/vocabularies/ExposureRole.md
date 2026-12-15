---
id: "enum:ExposureRole"
kind: "enum"
module: "D2"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D2.graphql#L140-L144"]
aliases: ["exposure role"]
capabilities: ["get"]
cardDigest: "sha256:386d38777deee1b5399d18a43a36c70febe463dd2177f9b45eeb5b8247f125fe"
---
# Enum ExposureRole

Role of an exposure attached to a context: the tested agent, a background co-exposure (e.g. exercise training), or the comparator.

Id `enum:ExposureRole` · module [D2](../modules/D2.md) · 3 values · used by 1 fields · raw SDL [sdl:ExposureRole](../sdl/ExposureRole.graphql)

## Values (3)

| value | description |
| --- | --- |
| `TESTED` |  |
| `BACKGROUND` |  |
| `COMPARATOR` |  |

Any value not listed here is not allowed in this release.

## Used by

- `ExposureRoleProperties`.`exposureRole`
