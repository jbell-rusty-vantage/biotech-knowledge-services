---
id: "pred:HOLDS_ROLE"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#HOLDS_ROLE"]
aliases: ["holds role"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:6595397cb3028a946724463d28684aa3dbd69d2800452c8cc5aede558b064c57"
---
# Predicate HOLDS_ROLE

| | |
| --- | --- |
| id | `pred:HOLDS_ROLE` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D7](../modules/D7.md) |
| subject types | [Person](../nodes/Person.md) |
| object types | [Organization](../nodes/Organization.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-AX-18`, `CQ-CL-05`, `CQ-EC-01`, `CQ-EC-03`, `CQ-EC-04`, `Q-D2-21`, `Q-D5-13`, `Q-D7-02`, `Q-D7-03`, `Q-D7-06`, `Q-D7-08`, `Q-D7-12`, `Q-D7-14`, `Q-D7-17`, `Q-D7-25` |

## Typed edge or Assertion only

A typed edge exists: [HOLDS_ROLE](../relationships/HOLDS_ROLE.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'HOLDS_ROLE'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#HOLDS_ROLE`
