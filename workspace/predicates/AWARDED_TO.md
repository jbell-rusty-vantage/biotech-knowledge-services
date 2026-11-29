---
id: "pred:AWARDED_TO"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#AWARDED_TO"]
aliases: ["awarded to"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:4ff712dee2a4937f3632f3860d72c1818b842c9d890d37ff822f0452446fd4c4"
---
# Predicate AWARDED_TO

| | |
| --- | --- |
| id | `pred:AWARDED_TO` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D7](../modules/D7.md) |
| subject types | [Award](../nodes/Award.md) |
| object types | [Organization](../nodes/Organization.md), [Person](../nodes/Person.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-EC-04`, `Q-D7-05`, `Q-D7-15`, `Q-D7-16`, `Q-D7-25` |

## Typed edge or Assertion only

A typed edge exists: [AWARDED_TO](../relationships/AWARDED_TO.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'AWARDED_TO'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#AWARDED_TO`
