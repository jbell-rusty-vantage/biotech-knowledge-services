---
id: "enum:RegistryKind"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D3.graphql#L77-L89"]
aliases: ["registry kind"]
capabilities: ["get"]
cardDigest: "sha256:fd00ef57203f6c03d8aff82f5be399c7a2cfd4a4467282cdeacbc4072ed93fbc"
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
