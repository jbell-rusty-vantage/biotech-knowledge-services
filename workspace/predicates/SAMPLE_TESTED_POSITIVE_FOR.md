---
id: "pred:SAMPLE_TESTED_POSITIVE_FOR"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#SAMPLE_TESTED_POSITIVE_FOR"]
aliases: ["sample tested positive for","SAMPLE_POSITIVE_OUTBREAK_STRAIN","sample positive outbreak strain"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:7178076f5a8924ff37d337ae4a5a6d45e4da4c222c7854fdfdfd54fbdd24571c"
---
# Predicate SAMPLE_TESTED_POSITIVE_FOR

| | |
| --- | --- |
| id | `pred:SAMPLE_TESTED_POSITIVE_FOR` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | [Lot](../nodes/Lot.md), [Product](../nodes/Product.md) |
| object types | [Taxon](../nodes/Taxon.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | [SAMPLE_POSITIVE_OUTBREAK_STRAIN](SAMPLE_POSITIVE_OUTBREAK_STRAIN.md) |
| questions | (none) |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'SAMPLE_TESTED_POSITIVE_FOR'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named SAMPLE_TESTED_POSITIVE_FOR.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#SAMPLE_TESTED_POSITIVE_FOR`
