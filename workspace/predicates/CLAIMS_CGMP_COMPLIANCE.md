---
id: "pred:CLAIMS_CGMP_COMPLIANCE"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#CLAIMS_CGMP_COMPLIANCE"]
aliases: ["claims cgmp compliance"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:f80d4a9fa597504fe13f49a7846f2cd6349fa5e2fb24aebe8013314abdec3884"
---
# Predicate CLAIMS_CGMP_COMPLIANCE

| | |
| --- | --- |
| id | `pred:CLAIMS_CGMP_COMPLIANCE` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D8](../modules/D8.md) |
| subject types | (none) |
| object types | (none) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-MF-06` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'CLAIMS_CGMP_COMPLIANCE'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named CLAIMS_CGMP_COMPLIANCE.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#CLAIMS_CGMP_COMPLIANCE`
