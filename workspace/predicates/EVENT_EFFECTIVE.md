---
id: "pred:EVENT_EFFECTIVE"
kind: "predicate"
module: "D13"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#EVENT_EFFECTIVE"]
aliases: ["event effective"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:d18ff325cfb932afb72bfb74999a5dd7df5260b45128167826e8208e7b0a98ad"
---
# Predicate EVENT_EFFECTIVE

| | |
| --- | --- |
| id | `pred:EVENT_EFFECTIVE` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D13](../modules/D13.md) |
| subject types | (none) |
| object types | (none) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-TM-03` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'EVENT_EFFECTIVE'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named EVENT_EFFECTIVE.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#EVENT_EFFECTIVE`
