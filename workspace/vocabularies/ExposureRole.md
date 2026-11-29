---
id: "enum:ExposureRole"
kind: "enum"
module: "D2"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D2.graphql#L140-L144"]
aliases: ["exposure role"]
capabilities: ["get"]
cardDigest: "sha256:e179203e2028c45490833ef5ab2a24575850c0be74c1d821e0145899d1227d42"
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
