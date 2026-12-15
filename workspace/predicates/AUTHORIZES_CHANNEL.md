---
id: "pred:AUTHORIZES_CHANNEL"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#AUTHORIZES_CHANNEL"]
aliases: ["authorizes channel"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:76b3fc74599ff508d77fef48d10d4e6d41bddaf5a1dce98a2cb25f47fcc41c8a"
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
