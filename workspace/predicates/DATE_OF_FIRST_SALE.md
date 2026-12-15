---
id: "pred:DATE_OF_FIRST_SALE"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#DATE_OF_FIRST_SALE"]
aliases: ["date of first sale"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:8ca3695b069e002cb64223fcb3306e12ffb9a51eb284c5537c93ad7f96b5cc50"
---
# Predicate DATE_OF_FIRST_SALE

| | |
| --- | --- |
| id | `pred:DATE_OF_FIRST_SALE` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D13](../modules/D13.md) |
| subject types | [Event](../nodes/Event.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D7-04` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#DATE_OF_FIRST_SALE`
