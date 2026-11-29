---
id: "enum:RegistryKind"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D3.graphql#L77-L89"]
aliases: ["registry kind"]
capabilities: ["get"]
cardDigest: "sha256:a4a932341c486097749f6425dd1f7160df105726ba79341a803fac6cf5dda9ad"
---
# Enum RegistryKind

Registry that issued the registration a version belongs to.

Id `enum:RegistryKind` · module [D3](../modules/D3.md) · 11 values · used by 1 fields · raw SDL [sdl:RegistryKind](../sdl/RegistryKind.graphql)

## Values (11)

| value | description |
| --- | --- |
| `CTGOV` |  |
| `ISRCTN` |  |
| `EU_CTR` |  |
| `EUDRACT` |  |
| `ANZCTR` |  |
| `CHICTR` |  |
| `DRKS` |  |
| `JRCT` |  |
| `CTRI` |  |
| `WHO_ICTRP` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [RegistrationVersion](../nodes/RegistrationVersion.md).`registry`
