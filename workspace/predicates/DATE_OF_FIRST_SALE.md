---
id: "pred:DATE_OF_FIRST_SALE"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#DATE_OF_FIRST_SALE"]
aliases: ["date of first sale"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:f5e6ed07edf956372c1f8dcd5263568a34d92593f1c2f1b6a669be9cd37fa2dc"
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
