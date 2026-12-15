---
id: "pred:ASSIGNED_TO"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#ASSIGNED_TO"]
aliases: ["assigned to"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:ccc9935c553e58b71243221146d160cdcf67425622726aa71d42a7dc6b3609ba"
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
