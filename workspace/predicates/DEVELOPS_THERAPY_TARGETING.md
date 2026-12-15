---
id: "pred:DEVELOPS_THERAPY_TARGETING"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#DEVELOPS_THERAPY_TARGETING"]
aliases: ["develops therapy targeting"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:b245954fa392c7f9fc165c6f6b6c3575c7940266157cf7c4ba1bdb1505b1ad96"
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
