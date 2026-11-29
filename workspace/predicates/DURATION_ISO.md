---
id: "pred:DURATION_ISO"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#DURATION_ISO"]
aliases: ["duration iso"]
capabilities: ["get","propose:node.upsert"]
cardDigest: "sha256:e4273105944d3c29d2a905c0e1316e05e2744ab22b732bf2ef8758bda1b9dc86"
---
# Predicate DURATION_ISO

| | |
| --- | --- |
| id | `pred:DURATION_ISO` |
| kind | **field** |
| route | **field** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [InterventionComponent](../nodes/InterventionComponent.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

FIELD predicate: an Assertion certifying a node field (`InterventionComponent.durationIso`); the value is written to the node and the Assertion carries its evidence.

## Write route

Proposal kinds: `node.upsert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#DURATION_ISO`
