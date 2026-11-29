---
id: "pred:INCLUDES_TEST"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#INCLUDES_TEST"]
aliases: ["includes test"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:28a9bd7a9038be81af1bc7bc093c6a7243fa4d50b8a58c4a030914b8fb61e7a0"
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
