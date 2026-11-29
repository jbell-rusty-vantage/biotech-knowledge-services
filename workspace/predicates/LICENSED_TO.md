---
id: "pred:LICENSED_TO"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#LICENSED_TO"]
aliases: ["licensed to"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:a5e332e8a42083bc3d940350cacd3704d33854c806ae9d55f25c82a525590424"
---
# Predicate LICENSED_TO

| | |
| --- | --- |
| id | `pred:LICENSED_TO` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | [Patent](../nodes/Patent.md) |
| object types | [Organization](../nodes/Organization.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-EC-01`, `Q-D8-11`, `Q-D8-21` |

## Typed edge or Assertion only

A typed edge exists: [LICENSED_TO](../relationships/LICENSED_TO.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'LICENSED_TO'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#LICENSED_TO`
