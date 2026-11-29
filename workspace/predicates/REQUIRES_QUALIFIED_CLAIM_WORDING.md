---
id: "pred:REQUIRES_QUALIFIED_CLAIM_WORDING"
kind: "predicate"
module: "D10"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#REQUIRES_QUALIFIED_CLAIM_WORDING"]
aliases: ["requires qualified claim wording"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:5fd506621e97704b8ffd6e08a10b8c3dad17a747f197fcbb284b9fb901fe2a59"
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
