---
id: "pred:CLINICALLY_MEANINGFUL"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#CLINICALLY_MEANINGFUL"]
aliases: ["clinically meaningful"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:46e9d8f3b359680ebc4df724b74bc18bd95cf6812de0b91e0bbc774f1f0cd6a5"
---
# Predicate CLINICALLY_MEANINGFUL

| | |
| --- | --- |
| id | `pred:CLINICALLY_MEANINGFUL` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [StudyResult](../nodes/StudyResult.md) |
| object types | (none) |
| literal forms | `valueBoolean` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-ST-10` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueBoolean`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#CLINICALLY_MEANINGFUL`
