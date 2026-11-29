---
id: "pred:AUTHORIZES_CHANNEL"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#AUTHORIZES_CHANNEL"]
aliases: ["authorizes channel"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:6d99bfcb32c9b914800bee68fea585427cb8d18633acbc1aea18d560e1cfc1f1"
---
# Predicate AUTHORIZES_CHANNEL

| | |
| --- | --- |
| id | `pred:AUTHORIZES_CHANNEL` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D7](../modules/D7.md) |
| subject types | [Brand](../nodes/Brand.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D6-06` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#AUTHORIZES_CHANNEL`
