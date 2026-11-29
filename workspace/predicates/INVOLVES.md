---
id: "pred:INVOLVES"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#INVOLVES"]
aliases: ["involves"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:bc66aa082fedc9b1f984c105ff83e9932e686f40f7a052347ce5e49b81548955"
---
# Predicate INVOLVES

| | |
| --- | --- |
| id | `pred:INVOLVES` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D13](../modules/D13.md) |
| subject types | [Event](../nodes/Event.md) |
| object types | [Organization](../nodes/Organization.md), [Person](../nodes/Person.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D13-03`, `Q-D13-06`, `Q-D13-14`, `Q-D13-15`, `Q-D13-21`, `Q-D13-23`, `Q-D13-25`, `Q-D13-33` |

## Typed edge or Assertion only

A typed edge exists: [INVOLVES](../relationships/INVOLVES.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'INVOLVES'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#INVOLVES`
