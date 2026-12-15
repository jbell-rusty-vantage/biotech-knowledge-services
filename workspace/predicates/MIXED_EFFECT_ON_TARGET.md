---
id: "pred:MIXED_EFFECT_ON_TARGET"
kind: "predicate"
module: "D5"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#MIXED_EFFECT_ON_TARGET"]
aliases: ["mixed effect on target"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:1226d8527a8ff9668b3b2f827b8429c924d898d3a93440098d2f235799dacb8b"
---
# Predicate MIXED_EFFECT_ON_TARGET

| | |
| --- | --- |
| id | `pred:MIXED_EFFECT_ON_TARGET` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D5](../modules/D5.md) |
| subject types | [FoodCategory](../nodes/FoodCategory.md) |
| object types | [Target](../nodes/Target.md) |
| literal forms | (none) |
| qualifiers | `coExposure`, `dose`, `outcomeUid`, `population` · required `population` |
| aliases | (none) |
| questions | `CQ-RC-05`, `CQ-RC-06`, `Q-D10-03`, `Q-D10-08`, `Q-D10-24`, `Q-D12-13`, `Q-D12-26`, `Q-D5-01`, `Q-D5-02`, `Q-D5-03`, `Q-D5-06`, `Q-D5-07`, `Q-D5-14`, `Q-D5-15` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'MIXED_EFFECT_ON_TARGET'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named MIXED_EFFECT_ON_TARGET.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#MIXED_EFFECT_ON_TARGET`
