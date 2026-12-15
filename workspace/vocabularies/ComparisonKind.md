---
id: "enum:ComparisonKind"
kind: "enum"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D3.graphql#L253-L259"]
aliases: ["comparison kind"]
capabilities: ["get"]
cardDigest: "sha256:3cdfa97fd44f3df868d5c3e7ec41f3f35f4becf0f3bddc6aeaa69fdea0ba1278"
---
# Enum ComparisonKind

(no description)

Id `enum:ComparisonKind` · module [D3](../modules/D3.md) · 4 values · used by 1 fields · raw SDL [sdl:ComparisonKind](../sdl/ComparisonKind.graphql)

## Values (4)

| value | description |
| --- | --- |
| `TIME_EFFECT_ACROSS_ARMS` | A change over time across treatment arms as reported by the source. The reference is a timepoint, without a designated comparator arm. |
| `BETWEEN_ARM` |  |
| `WITHIN_ARM_CHANGE` |  |
| `ARM_DESCRIPTIVE` |  |

Any value not listed here is not allowed in this release.

## Used by

- [StudyResult](../nodes/StudyResult.md).`comparisonKind`
