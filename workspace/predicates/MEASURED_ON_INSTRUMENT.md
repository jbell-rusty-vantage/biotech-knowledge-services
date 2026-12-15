---
id: "pred:MEASURED_ON_INSTRUMENT"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#MEASURED_ON_INSTRUMENT"]
aliases: ["measured on instrument"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:18061ccb8b05385f8940190a826ba4fcc740ee67d19100f56dcb7cf486791113"
---
# Predicate MEASURED_ON_INSTRUMENT

| | |
| --- | --- |
| id | `pred:MEASURED_ON_INSTRUMENT` |
| kind | **relationship** |
| route | **assertion-only** |
| status | registered |
| registrar | [D4](../modules/D4.md) |
| subject types | [AssayVersion](../nodes/AssayVersion.md) |
| object types | [Device](../nodes/Device.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-DX-01`, `Q-D4-09` |

## Typed edge or Assertion only

No typed edge. The fact is an Assertion only: `(s)<-[:HAS_SUBJECT]-(a:Assertion {predicate: 'MEASURED_ON_INSTRUMENT'})-[:HAS_OBJECT]->(o)` with evidence `(a)-[:HAS_EVIDENCE]->(:SourceLocator)`. Do not invent an edge named MEASURED_ON_INSTRUMENT.

## Write route

Proposal kinds: `assertion.relate`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#MEASURED_ON_INSTRUMENT`
