---
id: "pred:EVENT_ABOUT"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#EVENT_ABOUT"]
aliases: ["event about"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:4a870ac10226ee686b91cb784964790b3038e0dfb130f05aa51f607bf28e0fb4"
---
# Predicate EVENT_ABOUT

| | |
| --- | --- |
| id | `pred:EVENT_ABOUT` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D13](../modules/D13.md) |
| subject types | (none) |
| object types | [Subjectable](../interfaces/Subjectable.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D13-02`, `Q-D13-03`, `Q-D13-05`, `Q-D13-07`, `Q-D13-16`, `Q-D13-26`, `Q-D13-33` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'EVENT_ABOUT'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named EVENT_ABOUT.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#EVENT_ABOUT`
