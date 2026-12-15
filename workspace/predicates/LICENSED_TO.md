---
id: "pred:LICENSED_TO"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#LICENSED_TO"]
aliases: ["licensed to"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:6421fc445a9e55b7ee84e4a0c6c3011f69bfb7ae5c601b8e9ee5eb4632e63afe"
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
