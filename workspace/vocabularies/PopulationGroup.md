---
id: "enum:PopulationGroup"
kind: "enum"
module: "D5"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D5.graphql#L141-L157"]
aliases: ["population group"]
capabilities: ["get"]
cardDigest: "sha256:1e8abce0c8acaaf2cb1d8735cbda92358677be5cf0e72c57d8b8dddd0d7add24"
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
