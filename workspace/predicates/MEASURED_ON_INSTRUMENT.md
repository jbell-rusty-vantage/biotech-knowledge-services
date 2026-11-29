---
id: "pred:MEASURED_ON_INSTRUMENT"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#MEASURED_ON_INSTRUMENT"]
aliases: ["measured on instrument"]
capabilities: ["get","neighbors","propose:assertion.relate"]
cardDigest: "sha256:c22d711615aeeabdcac772feefe17621467d3f77c9285f5637eedf1d2454e02e"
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
