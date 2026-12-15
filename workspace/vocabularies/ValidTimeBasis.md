---
id: "enum:ValidTimeBasis"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L195-L201"]
aliases: ["valid time basis"]
capabilities: ["get"]
cardDigest: "sha256:bacdda1efe187185314c0273580e4d0fb4c924b04c8fc6c09ffa61cfec1a968f"
---
# Enum ValidTimeBasis

Why a valid-time bound has its value; OBSERVATION_ONLY and UNKNOWN force a null bound.

Id `enum:ValidTimeBasis` · module [K](../modules/K.md) · 5 values · used by 20 fields · raw SDL [sdl:ValidTimeBasis](../sdl/ValidTimeBasis.graphql)

## Values (5)

| value | description |
| --- | --- |
| `STATED_BY_SOURCE` |  |
| `PUBLICATION_PROXY` |  |
| `OBSERVATION_ONLY` |  |
| `INFERRED` |  |
| `UNKNOWN` |  |

Any value not listed here is not allowed in this release.

## Used by

- `AssertedEdgeProperties`.`validFromBasis`
- `AssertedEdgeProperties`.`validToBasis`
- `IdentifierLinkProperties`.`validFromBasis`
- `IdentifierLinkProperties`.`validToBasis`
- [Assertion](../nodes/Assertion.md).`validFromBasis`
- [Assertion](../nodes/Assertion.md).`validToBasis`
- `ContentEdgeProperties`.`validFromBasis`
- `ContentEdgeProperties`.`validToBasis`
- `StudyRoleEdgeProperties`.`validFromBasis`
- `StudyRoleEdgeProperties`.`validToBasis`
- `RoleEdgeProperties`.`validFromBasis`
- `RoleEdgeProperties`.`validToBasis`
- `StakeEdgeProperties`.`validFromBasis`
- `StakeEdgeProperties`.`validToBasis`
- `ValueEdgeProperties`.`validFromBasis`
- `ValueEdgeProperties`.`validToBasis`
- `ControlEdgeProperties`.`validFromBasis`
- `ControlEdgeProperties`.`validToBasis`
- [Event](../nodes/Event.md).`startedAtBasis`
- [Event](../nodes/Event.md).`effectiveFromBasis`
