---
id: "pred:DOSAGE_FORM"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#DOSAGE_FORM"]
aliases: ["dosage form"]
capabilities: ["get","propose:node.upsert"]
cardDigest: "sha256:412c8950b5294b02918cb3650ddefc2e16fb7fdc3e8e374190c0f421ff29f72b"
---
# Predicate DOSAGE_FORM

| | |
| --- | --- |
| id | `pred:DOSAGE_FORM` |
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

FIELD predicate: an Assertion certifying a node field (`InterventionComponent.dosageForm`); the value is written to the node and the Assertion carries its evidence.

## Write route

Proposal kinds: `node.upsert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#DOSAGE_FORM`
