---
id: "enum:SemanticVerdict"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L277-L293"]
aliases: ["semantic verdict"]
capabilities: ["get"]
cardDigest: "sha256:8249c45129829a7ce5af106d4aeaa35628b55ec66f9fd81172de26529205260f"
---
# Enum SemanticVerdict

verification.v1 SemanticVerdictSchema (the verdict lattice), stored in SCREAMING_SNAKE spelling.

Id `enum:SemanticVerdict` · module [K](../modules/K.md) · 15 values · used by 4 fields · raw SDL [sdl:SemanticVerdict](../sdl/SemanticVerdict.graphql)

## Values (15)

| value | description |
| --- | --- |
| `PENDING_SEMANTIC_REVIEW` |  |
| `DIRECTLY_SUPPORTED` |  |
| `SUPPORTED_WITH_QUALIFICATION` |  |
| `PARTIALLY_SUPPORTED` |  |
| `CONTEXT_ONLY` |  |
| `CONTRADICTED` |  |
| `MIXED_OR_CONFLICTING` |  |
| `NOT_SUPPORTED` |  |
| `INSUFFICIENT_EVIDENCE` |  |
| `UNVERIFIABLE` |  |
| `SOURCE_UNAVAILABLE` |  |
| `LOCATOR_ERROR` |  |
| `PARSER_ERROR` |  |
| `DERIVED_VERIFIED` |  |
| `DERIVED_FAILED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Adjudication](../nodes/Adjudication.md).`verdict`
- [Claim](../nodes/Claim.md).`latestVerdict`
- [Assessment](../nodes/Assessment.md).`verdict`
- [Report](../nodes/Report.md).`verdict`
