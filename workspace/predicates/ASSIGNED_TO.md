---
id: "pred:ASSIGNED_TO"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#ASSIGNED_TO"]
aliases: ["assigned to"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:ba1824109d3f47e3953c9843501e1859e68c4658166a732756325c3043bfb38c"
---
# Predicate ASSIGNED_TO

| | |
| --- | --- |
| id | `pred:ASSIGNED_TO` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | [Patent](../nodes/Patent.md) |
| object types | [Organization](../nodes/Organization.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-EC-01`, `Q-D8-10`, `Q-D8-11` |

## Typed edge or Assertion only

A typed edge exists: [ASSIGNED_TO](../relationships/ASSIGNED_TO.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'ASSIGNED_TO'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#ASSIGNED_TO`
