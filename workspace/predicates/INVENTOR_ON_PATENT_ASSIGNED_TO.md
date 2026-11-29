---
id: "pred:INVENTOR_ON_PATENT_ASSIGNED_TO"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#INVENTOR_ON_PATENT_ASSIGNED_TO"]
aliases: ["inventor on patent assigned to"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:d115c4ea8b229107d816fbee17afcdaab4fe0028f5b2f1ea018cae9bd58825d9"
---
# Predicate INVENTOR_ON_PATENT_ASSIGNED_TO

| | |
| --- | --- |
| id | `pred:INVENTOR_ON_PATENT_ASSIGNED_TO` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D7](../modules/D7.md) |
| subject types | [Person](../nodes/Person.md) |
| object types | [Organization](../nodes/Organization.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'INVENTOR_ON_PATENT_ASSIGNED_TO'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named INVENTOR_ON_PATENT_ASSIGNED_TO.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#INVENTOR_ON_PATENT_ASSIGNED_TO`
