---
id: "pred:RECORDING_OF"
kind: "predicate"
module: "D9"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#RECORDING_OF"]
aliases: ["recording of"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:1d9350dac471dab071fdee37afe7b6689e1bb353f1d6d5e4d88cab7664500afc"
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
