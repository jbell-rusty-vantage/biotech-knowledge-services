---
id: "pred:HAS_CLAIM_CONDITION"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_CLAIM_CONDITION"]
aliases: ["has claim condition"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:0e9db68cfe10b206d69126d27e5ec0e58e75e3632b7e5194cf03178b2c74a6ea"
---
# Predicate HAS_CLAIM_CONDITION

| | |
| --- | --- |
| id | `pred:HAS_CLAIM_CONDITION` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | [Claim](../nodes/Claim.md), [RegulatoryRecord](../nodes/RegulatoryRecord.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D12-18` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#HAS_CLAIM_CONDITION`
