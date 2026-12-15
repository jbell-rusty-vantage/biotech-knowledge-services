---
id: "pred:AWARDED_TO"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#AWARDED_TO"]
aliases: ["awarded to"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:d1bdcfdcc462ff0326733da9ad88759fb38e4e26a4554a7b788749af17445cf5"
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
