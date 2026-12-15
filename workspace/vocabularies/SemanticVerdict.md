---
id: "enum:SemanticVerdict"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L277-L293"]
aliases: ["semantic verdict"]
capabilities: ["get"]
cardDigest: "sha256:6e46b5ce0825a04a698aa5068b4089829f4f2eb90730e030f3ef90945f060c01"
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
