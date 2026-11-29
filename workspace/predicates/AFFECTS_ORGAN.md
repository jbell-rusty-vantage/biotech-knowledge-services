---
id: "pred:AFFECTS_ORGAN"
kind: "predicate"
module: "D2"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#AFFECTS_ORGAN"]
aliases: ["affects organ"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:2807c01a71b37d400f3d450b5976bc3be7c85b192b871c9553817bc4ee72811a"
---
# Predicate AFFECTS_ORGAN

| | |
| --- | --- |
| id | `pred:AFFECTS_ORGAN` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D2](../modules/D2.md) |
| subject types | [Condition](../nodes/Condition.md), [Mechanism](../nodes/Mechanism.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#AFFECTS_ORGAN`
