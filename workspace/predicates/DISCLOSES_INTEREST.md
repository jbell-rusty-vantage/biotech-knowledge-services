---
id: "pred:DISCLOSES_INTEREST"
kind: "predicate"
module: "D9"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#DISCLOSES_INTEREST"]
aliases: ["discloses interest","COMPETING_INTEREST_STATED","DECLARES_NO_COMPETING_INTEREST","DISCLOSES_AFFILIATE_COMMISSION","DISCLOSES_SUPPORT_FROM","competing interest stated","declares no competing interest","discloses affiliate commission","discloses support from"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:691db65cd476b3388a861f4bbeaf77df6b970f61175c0acda38dd68e51ea6b16"
---
# Predicate DISCLOSES_INTEREST

| | |
| --- | --- |
| id | `pred:DISCLOSES_INTEREST` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D9](../modules/D9.md) |
| subject types | [MediaWork](../nodes/MediaWork.md), [Organization](../nodes/Organization.md), [Person](../nodes/Person.md), [Publication](../nodes/Publication.md) |
| object types | [Organization](../nodes/Organization.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | [COMPETING_INTEREST_STATED](COMPETING_INTEREST_STATED.md), [DECLARES_NO_COMPETING_INTEREST](DECLARES_NO_COMPETING_INTEREST.md), [DISCLOSES_AFFILIATE_COMMISSION](DISCLOSES_AFFILIATE_COMMISSION.md), [DISCLOSES_SUPPORT_FROM](DISCLOSES_SUPPORT_FROM.md) |
| questions | `CQ-CL-05`, `CQ-CL-08`, `Q-D10-21`, `Q-D9-01`, `Q-K-15` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'DISCLOSES_INTEREST'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named DISCLOSES_INTEREST.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#DISCLOSES_INTEREST`
