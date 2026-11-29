---
id: "pred:INTERPRETS_RESULT"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#INTERPRETS_RESULT"]
aliases: ["interprets result"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:a0717acf6b64564bc7a6b5c72b15616949759e1d359790c07945c3ca7bff7808"
---
# Predicate INTERPRETS_RESULT

| | |
| --- | --- |
| id | `pred:INTERPRETS_RESULT` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [ChemicalSubstance](../nodes/ChemicalSubstance.md), [StudyResult](../nodes/StudyResult.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#INTERPRETS_RESULT`
