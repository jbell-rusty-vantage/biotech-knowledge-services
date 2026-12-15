---
id: "pred:REVISES"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#REVISES"]
aliases: ["revises"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:0e0ebd802791eaeb24a5766747100b34678ea62a67e0317537c1c8453d43a9b7"
---
# Predicate REVISES

| | |
| --- | --- |
| id | `pred:REVISES` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [Publication](../nodes/Publication.md) |
| object types | [Publication](../nodes/Publication.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-EV-05`, `Q-D3-03`, `Q-D3-11`, `Q-D3-12` |

## Typed edge or Assertion only

A typed edge exists: [REVISES](../relationships/REVISES.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'REVISES'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#REVISES`
