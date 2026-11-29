---
id: "pred:RANKS_OPTION"
kind: "predicate"
module: "D10"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#RANKS_OPTION"]
aliases: ["ranks option"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:def635af3dff164a8d64d309aea20b5220eaa8dd591d27391561a17cc5ce301b"
---
# Predicate RANKS_OPTION

| | |
| --- | --- |
| id | `pred:RANKS_OPTION` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D10](../modules/D10.md) |
| subject types | [Product](../nodes/Product.md) |
| object types | (none) |
| literal forms | `valueNumber`, `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D10-10`, `Q-D10-11` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueNumber`, `valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#RANKS_OPTION`
