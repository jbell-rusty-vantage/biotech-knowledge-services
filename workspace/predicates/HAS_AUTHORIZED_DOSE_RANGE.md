---
id: "pred:HAS_AUTHORIZED_DOSE_RANGE"
kind: "predicate"
module: "D5"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_AUTHORIZED_DOSE_RANGE"]
aliases: ["has authorized dose range"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:924a4d67dca8ebed8c327e780dc1785b2c2009b9651e9198967d97e6073f12a6"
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
