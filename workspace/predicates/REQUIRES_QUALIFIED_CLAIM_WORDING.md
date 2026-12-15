---
id: "pred:REQUIRES_QUALIFIED_CLAIM_WORDING"
kind: "predicate"
module: "D10"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#REQUIRES_QUALIFIED_CLAIM_WORDING"]
aliases: ["requires qualified claim wording"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:c057d1681e26fcc944fc116216ae31b9f6c0e5e0383b847094a04270eed74f04"
---
# Predicate REQUIRES_QUALIFIED_CLAIM_WORDING

| | |
| --- | --- |
| id | `pred:REQUIRES_QUALIFIED_CLAIM_WORDING` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D10](../modules/D10.md) |
| subject types | [Claim](../nodes/Claim.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D10-09` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#REQUIRES_QUALIFIED_CLAIM_WORDING`
