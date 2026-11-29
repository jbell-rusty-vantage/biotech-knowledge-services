---
id: "pred:PERFORMED_BY_LAB"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#PERFORMED_BY_LAB"]
aliases: ["performed by lab"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:34df0bb74e15588db37bd09bdee46902f9b5510bf51ca29c2317aa9494f92252"
---
# Predicate PERFORMED_BY_LAB

| | |
| --- | --- |
| id | `pred:PERFORMED_BY_LAB` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D4](../modules/D4.md) |
| subject types | [AssayVersion](../nodes/AssayVersion.md) |
| object types | [Organization](../nodes/Organization.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-DX-01`, `CQ-DX-03`, `Q-D4-04` |

## Typed edge or Assertion only

A typed edge exists: [PERFORMED_BY_LAB](../relationships/PERFORMED_BY_LAB.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'PERFORMED_BY_LAB'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#PERFORMED_BY_LAB`
