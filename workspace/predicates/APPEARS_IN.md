---
id: "pred:APPEARS_IN"
kind: "predicate"
module: "D9"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#APPEARS_IN"]
aliases: ["appears in"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:d2b7254a414eb0bdb8f591fa5519d03c4e7832833608b5bdf7abe8dbd5c1cd50"
---
# Predicate APPEARS_IN

| | |
| --- | --- |
| id | `pred:APPEARS_IN` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D9](../modules/D9.md) |
| subject types | [Person](../nodes/Person.md) |
| object types | [MediaWork](../nodes/MediaWork.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-CL-08`, `Q-D9-16`, `Q-D9-18` |

## Typed edge or Assertion only

A typed edge exists: [APPEARS_IN](../relationships/APPEARS_IN.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'APPEARS_IN'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#APPEARS_IN`
