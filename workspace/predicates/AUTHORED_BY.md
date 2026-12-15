---
id: "pred:AUTHORED_BY"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#AUTHORED_BY"]
aliases: ["authored by","AUTHORED","PROTOCOL_AUTHORED_BY","authored","protocol authored by"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:215038607739e7e1de35f53423dc9ec0c64b163beb04cb8a531e565d1430bd5d"
---
# Predicate AUTHORED_BY

| | |
| --- | --- |
| id | `pred:AUTHORED_BY` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [Protocol](../nodes/Protocol.md), [ProtocolEdition](../nodes/ProtocolEdition.md), [Publication](../nodes/Publication.md) |
| object types | [Organization](../nodes/Organization.md), [Person](../nodes/Person.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | [AUTHORED](AUTHORED.md), [PROTOCOL_AUTHORED_BY](PROTOCOL_AUTHORED_BY.md) |
| questions | `Q-D3-03`, `Q-D3-08`, `Q-D3-12`, `Q-D9-13` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'AUTHORED_BY'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named AUTHORED_BY.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#AUTHORED_BY`
