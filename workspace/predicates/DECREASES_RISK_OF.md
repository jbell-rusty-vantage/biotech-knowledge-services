---
id: "pred:DECREASES_RISK_OF"
kind: "predicate"
module: "D2"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#DECREASES_RISK_OF"]
aliases: ["decreases risk of"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:70b97abd0ee7f6e9539e94f9a96694786e31eda65185d3b1e1ecf6299d67b26e"
---
# Predicate DECREASES_RISK_OF

| | |
| --- | --- |
| id | `pred:DECREASES_RISK_OF` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D2](../modules/D2.md) |
| subject types | [Condition](../nodes/Condition.md), [Mechanism](../nodes/Mechanism.md), [MolecularEntity](../nodes/MolecularEntity.md) |
| object types | [Condition](../nodes/Condition.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D2-14`, `Q-D2-26` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'DECREASES_RISK_OF'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named DECREASES_RISK_OF.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#DECREASES_RISK_OF`
