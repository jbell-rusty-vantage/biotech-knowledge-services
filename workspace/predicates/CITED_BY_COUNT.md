---
id: "pred:CITED_BY_COUNT"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#CITED_BY_COUNT"]
aliases: ["cited by count"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:251bb6e0cee4930769b0a2032a12843833950ec121461e6b191acaaa1709f40c"
---
# Predicate CITED_BY_COUNT

| | |
| --- | --- |
| id | `pred:CITED_BY_COUNT` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [Publication](../nodes/Publication.md) |
| object types | (none) |
| literal forms | `valueNumber` ({citations}) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D3-15` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueNumber`, unit {citations}) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#CITED_BY_COUNT`
