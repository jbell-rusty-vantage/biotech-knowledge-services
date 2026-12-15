---
id: "pred:DELIVERS"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#DELIVERS"]
aliases: ["delivers"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:c31dc36bd195ac636f8df7a94b0dd21f4f113c185e811b754b85940ad7551239"
---
# Predicate DELIVERS

| | |
| --- | --- |
| id | `pred:DELIVERS` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D4](../modules/D4.md) |
| subject types | [Product](../nodes/Product.md) |
| object types | [Device](../nodes/Device.md), [LabTest](../nodes/LabTest.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D4-01`, `Q-D4-08`, `Q-D4-09`, `Q-D4-10`, `Q-D4-13`, `Q-D4-18`, `Q-D4-24` |

## Typed edge or Assertion only

A typed edge exists: [DELIVERS](../relationships/DELIVERS.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'DELIVERS'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#DELIVERS`
