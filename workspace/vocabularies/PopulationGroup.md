---
id: "enum:PopulationGroup"
kind: "enum"
module: "D5"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D5.graphql#L141-L157"]
aliases: ["population group"]
capabilities: ["get"]
cardDigest: "sha256:e5c547154bd6d41d1eb80761994a7f9abb574914a008479ccbac563998ab9eb2"
---
# Enum PopulationGroup

Non-personal population codes used by step applicability, UseConstraint scope and the mandatory population qualifier of D5 assertions (`population:<CODE>`). Diseases are D2 Conditions, not codes.

Id `enum:PopulationGroup` · module [D5](../modules/D5.md) · 14 values · used by 2 fields · raw SDL [sdl:PopulationGroup](../sdl/PopulationGroup.graphql)

## Values (14)

| value | description |
| --- | --- |
| `UNSPECIFIED` | The source names no population; explicit, never read as 'everyone'. |
| `GENERAL_ADULTS` |  |
| `OLDER_ADULTS` |  |
| `ADOLESCENTS` |  |
| `CHILDREN` |  |
| `INFANTS` |  |
| `PREGNANT` |  |
| `LACTATING` |  |
| `TRYING_TO_CONCEIVE` |  |
| `ATHLETES` |  |
| `PRE_SURGERY` |  |
| `IMMUNOSUPPRESSED` |  |
| `ON_PRESCRIPTION_MEDICATION` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [ProtocolStep](../nodes/ProtocolStep.md).`appliesToPopulations`
- [UseConstraint](../nodes/UseConstraint.md).`scopePopulations`
