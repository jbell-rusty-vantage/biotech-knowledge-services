---
id: "pred:INVOLVES"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#INVOLVES"]
aliases: ["involves"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:a8c8d04707ccb1c4711384366b12e9136fe83c8e778426ba2ceea07684a10414"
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
