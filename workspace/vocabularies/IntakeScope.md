---
id: "enum:IntakeScope"
kind: "enum"
module: "D5"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D5.graphql#L134-L138"]
aliases: ["intake scope"]
capabilities: ["get"]
cardDigest: "sha256:f79d70f08bea3ea889ff34cc18d775d41feb670af849887c73552f23354d0877"
---
# Enum IntakeScope

Intake scope of a dose or limit: an upper limit for supplemental magnesium is not comparable with total intake (Q-D5-06).

Id `enum:IntakeScope` · module [D5](../modules/D5.md) · 3 values · used by 2 fields · raw SDL [sdl:IntakeScope](../sdl/IntakeScope.graphql)

## Values (3)

| value | description |
| --- | --- |
| `SUPPLEMENTAL_ONLY` |  |
| `TOTAL_INTAKE` |  |
| `NOT_STATED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [ProtocolStep](../nodes/ProtocolStep.md).`intakeScope`
- [UseConstraint](../nodes/UseConstraint.md).`intakeScope`
