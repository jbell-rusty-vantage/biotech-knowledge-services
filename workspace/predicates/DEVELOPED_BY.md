---
id: "pred:DEVELOPED_BY"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#DEVELOPED_BY"]
aliases: ["developed by"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:aa4a6065f33553d31c044779d2456e8de087f0d20e9ea6980860791384cd71b0"
---
# Predicate DEVELOPED_BY

| | |
| --- | --- |
| id | `pred:DEVELOPED_BY` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D14](../modules/D14.md) |
| subject types | [ModelVersion](../nodes/ModelVersion.md) |
| object types | [Organization](../nodes/Organization.md), [Person](../nodes/Person.md) |
| literal forms | (none) |
| qualifiers | `developerRole` |
| aliases | (none) |
| questions | `Q-D14-01`, `Q-D14-03`, `Q-D14-06` |

## Typed edge or Assertion only

A typed edge exists: [DEVELOPED_BY](../relationships/DEVELOPED_BY.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'DEVELOPED_BY'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#DEVELOPED_BY`
