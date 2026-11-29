---
id: "pred:DEVELOPS_THERAPY_TARGETING"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#DEVELOPS_THERAPY_TARGETING"]
aliases: ["develops therapy targeting"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:a86cca08edc8c4b3597a75664675dda5c79344ad1bbac31c82d4876e91877156"
---
# Predicate DEVELOPS_THERAPY_TARGETING

| | |
| --- | --- |
| id | `pred:DEVELOPS_THERAPY_TARGETING` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D7](../modules/D7.md) |
| subject types | [Organization](../nodes/Organization.md) |
| object types | [Mechanism](../nodes/Mechanism.md), [MolecularEntity](../nodes/MolecularEntity.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D2-17` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'DEVELOPS_THERAPY_TARGETING'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named DEVELOPS_THERAPY_TARGETING.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#DEVELOPS_THERAPY_TARGETING`
