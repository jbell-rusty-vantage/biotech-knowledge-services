---
id: "pred:RANKS_OPTION"
kind: "predicate"
module: "D10"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#RANKS_OPTION"]
aliases: ["ranks option"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:e1060ce7c086aae1a0f5766a3ae325b40ab42cef17c6534b9be85b805944222d"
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
