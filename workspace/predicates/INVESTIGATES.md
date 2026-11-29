---
id: "pred:INVESTIGATES"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#INVESTIGATES"]
aliases: ["investigates"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:ed39cc04bc5a347828fa1c2889da692751815138d86d8e3ebea591ae12fdea9d"
---
# Predicate INVESTIGATES

| | |
| --- | --- |
| id | `pred:INVESTIGATES` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [Study](../nodes/Study.md) |
| object types | [Condition](../nodes/Condition.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D2-06`, `Q-D3-10` |

## Typed edge or Assertion only

A typed edge exists: [INVESTIGATES](../relationships/INVESTIGATES.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'INVESTIGATES'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#INVESTIGATES`
