---
id: "enum:PolicyOutcome"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L296-L302"]
aliases: ["policy outcome"]
capabilities: ["get"]
cardDigest: "sha256:120c685af085c05da8cce340783e07137dac2412514252903aabc9dc43758e71"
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
