---
id: "pred:CLAIMS_CGMP_COMPLIANCE"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#CLAIMS_CGMP_COMPLIANCE"]
aliases: ["claims cgmp compliance"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:469053ed57864a1ed7c4f1c96aa3fc73b1d9bc906bc194d11c7c4de8e9ff50de"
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
