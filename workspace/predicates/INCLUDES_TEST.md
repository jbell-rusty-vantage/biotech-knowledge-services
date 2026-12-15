---
id: "pred:INCLUDES_TEST"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#INCLUDES_TEST"]
aliases: ["includes test"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:5303360e7cc11663bca71d3f2984237c808b3fcbdede39e41707124bd1c6753a"
---
# Predicate INCLUDES_TEST

| | |
| --- | --- |
| id | `pred:INCLUDES_TEST` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D4](../modules/D4.md) |
| subject types | [LabTest](../nodes/LabTest.md) |
| object types | [LabTest](../nodes/LabTest.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D4-03`, `Q-D4-25` |

## Typed edge or Assertion only

A typed edge exists: [INCLUDES_TEST](../relationships/INCLUDES_TEST.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'INCLUDES_TEST'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#INCLUDES_TEST`
