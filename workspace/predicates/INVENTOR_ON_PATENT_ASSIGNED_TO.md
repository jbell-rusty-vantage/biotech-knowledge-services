---
id: "pred:INVENTOR_ON_PATENT_ASSIGNED_TO"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#INVENTOR_ON_PATENT_ASSIGNED_TO"]
aliases: ["inventor on patent assigned to"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:855e50f1bf83c097b6ec2aa2c51d10c66fc19f5083fb1e9df3760a13df5dd977"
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
