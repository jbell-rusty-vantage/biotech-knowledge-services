---
id: "pred:FAMILY_OR_PERSONAL_RELATIONSHIP"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#FAMILY_OR_PERSONAL_RELATIONSHIP"]
aliases: ["family or personal relationship"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:2752f413c691a9f8e2d751107838790b164b832030a5b6080c3293deb81fa1c2"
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
