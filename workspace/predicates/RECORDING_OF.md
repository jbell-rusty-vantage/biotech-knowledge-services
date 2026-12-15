---
id: "pred:RECORDING_OF"
kind: "predicate"
module: "D9"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#RECORDING_OF"]
aliases: ["recording of"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:c09b3281bc8bc7eae7cfa0792f73bc9265f155ef4046d39dbfe00a673c4e9caa"
---
# Predicate RECORDING_OF

| | |
| --- | --- |
| id | `pred:RECORDING_OF` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D9](../modules/D9.md) |
| subject types | [Event](../nodes/Event.md), [MediaWork](../nodes/MediaWork.md) |
| object types | [Event](../nodes/Event.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D13-25`, `Q-D9-18` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'RECORDING_OF'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named RECORDING_OF.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#RECORDING_OF`
