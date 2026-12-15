---
id: "pred:APPEARS_IN"
kind: "predicate"
module: "D9"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#APPEARS_IN"]
aliases: ["appears in"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:ed5d89decff342032f79da423f2af9563afb119f0e974302cb82e0d26e3fe2f2"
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
