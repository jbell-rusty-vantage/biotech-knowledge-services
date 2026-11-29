---
id: "enum:IntakeScope"
kind: "enum"
module: "D5"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D5.graphql#L134-L138"]
aliases: ["intake scope"]
capabilities: ["get"]
cardDigest: "sha256:77c0c56a03590c2227ea290ce87e351291f986bee2acdfb145ae1991afe5b0bc"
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
