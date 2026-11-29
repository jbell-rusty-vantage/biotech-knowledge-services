---
id: "pred:ADMINISTERED_MATERIAL_PURITY"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#ADMINISTERED_MATERIAL_PURITY"]
aliases: ["administered material purity"]
capabilities: ["get","propose:node.upsert"]
cardDigest: "sha256:fb067e42d6448cfde0af4cf9f055a00ef93a6217e9095abc0a689485bdb26f16"
---
# Predicate ADMINISTERED_MATERIAL_PURITY

| | |
| --- | --- |
| id | `pred:ADMINISTERED_MATERIAL_PURITY` |
| kind | **field** |
| route | **field** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [InterventionComponent](../nodes/InterventionComponent.md) |
| object types | [Assertion](../nodes/Assertion.md) |
| literal forms | `valueNumber` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-ID-06`, `Q-D1-08` |

## Typed edge or Assertion only

FIELD predicate: an Assertion certifying a node field; the value is written to the node and the Assertion carries its evidence.

## Write route

Proposal kinds: `node.upsert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#ADMINISTERED_MATERIAL_PURITY`
