---
id: "enum:PolicyOutcome"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L296-L302"]
aliases: ["policy outcome"]
capabilities: ["get"]
cardDigest: "sha256:b761e7d49b12d58c6771e987a3a18e74d9658610f5550114e8a03d6b42f0954e"
---
# Enum PolicyOutcome

verification.v1 PolicyOutcomeSchema.

Id `enum:PolicyOutcome` · module [K](../modules/K.md) · 5 values · used by 3 fields · raw SDL [sdl:PolicyOutcome](../sdl/PolicyOutcome.graphql)

## Values (5)

| value | description |
| --- | --- |
| `PASS` |  |
| `PASS_WITH_WARNINGS` |  |
| `REVIEW` |  |
| `FAIL` |  |
| `ABSTAIN` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Adjudication](../nodes/Adjudication.md).`policyOutcome`
- [Report](../nodes/Report.md).`policyOutcome`
- [Activity](../nodes/Activity.md).`policyOutcome`
