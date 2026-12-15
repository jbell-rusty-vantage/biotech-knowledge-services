---
id: "enum:ReferenceIntervalDerivation"
kind: "enum"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D4.graphql#L240-L248"]
aliases: ["reference interval derivation"]
capabilities: ["get"]
cardDigest: "sha256:25e1d99e675169484ce4baedbf7ef81566f6f5cf4d48f64b3438c9b6db6da85e"
---
# Enum ReferenceIntervalDerivation

Pinned ReferenceIntervalDerivation plus VENDOR_DEFINED.

Id `enum:ReferenceIntervalDerivation` · module [D4](../modules/D4.md) · 7 values · used by 1 fields · raw SDL [sdl:ReferenceIntervalDerivation](../sdl/ReferenceIntervalDerivation.graphql)

## Values (7)

| value | description |
| --- | --- |
| `ESTABLISHED` |  |
| `TRANSFERRED` |  |
| `VERIFIED` |  |
| `ADOPTED_FROM_MANUFACTURER` |  |
| `ADOPTED_FROM_GUIDELINE` |  |
| `VENDOR_DEFINED` |  |
| `NOT_REPORTED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [ReferenceIntervalVersion](../nodes/ReferenceIntervalVersion.md).`derivation`
