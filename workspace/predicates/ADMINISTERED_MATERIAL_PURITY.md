---
id: "pred:ADMINISTERED_MATERIAL_PURITY"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#ADMINISTERED_MATERIAL_PURITY"]
aliases: ["administered material purity"]
capabilities: ["get","propose:node.upsert"]
cardDigest: "sha256:7cdd85d144a7eb8be81d30b0bd12f62e10eac0487d511778ac9bd8bf0d58ec2a"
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
