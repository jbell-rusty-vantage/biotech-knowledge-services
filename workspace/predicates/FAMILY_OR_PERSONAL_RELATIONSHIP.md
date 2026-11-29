---
id: "pred:FAMILY_OR_PERSONAL_RELATIONSHIP"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#FAMILY_OR_PERSONAL_RELATIONSHIP"]
aliases: ["family or personal relationship"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:5c000388619058dcf583f29e4b3a9db502027fa7e9ac084b92476473fb5e52ce"
---
# Predicate FAMILY_OR_PERSONAL_RELATIONSHIP

| | |
| --- | --- |
| id | `pred:FAMILY_OR_PERSONAL_RELATIONSHIP` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D7](../modules/D7.md) |
| subject types | [Person](../nodes/Person.md) |
| object types | [Person](../nodes/Person.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'FAMILY_OR_PERSONAL_RELATIONSHIP'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named FAMILY_OR_PERSONAL_RELATIONSHIP.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#FAMILY_OR_PERSONAL_RELATIONSHIP`
