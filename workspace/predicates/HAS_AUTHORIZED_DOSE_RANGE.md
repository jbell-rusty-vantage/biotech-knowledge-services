---
id: "pred:HAS_AUTHORIZED_DOSE_RANGE"
kind: "predicate"
module: "D5"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_AUTHORIZED_DOSE_RANGE"]
aliases: ["has authorized dose range"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:7a25c790d8a6f1c75e9f04d0775d104c0b7bc06ce0cb830558db7c3f5bd91f2e"
---
# Predicate HAS_AUTHORIZED_DOSE_RANGE

| | |
| --- | --- |
| id | `pred:HAS_AUTHORIZED_DOSE_RANGE` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D5](../modules/D5.md) |
| subject types | [Constituent](../nodes/Constituent.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | `jurisdiction`, `population`, `use` · required `population` |
| aliases | (none) |
| questions | `Q-D5-06`, `Q-D5-21` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#HAS_AUTHORIZED_DOSE_RANGE`
