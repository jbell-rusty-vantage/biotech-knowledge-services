---
id: "enum:ValidTimeBasis"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L195-L201"]
aliases: ["valid time basis"]
capabilities: ["get"]
cardDigest: "sha256:c98dba740df3fcf4939c4eb6879120f9da459007a9e10eb6db8eabc55766c219"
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
