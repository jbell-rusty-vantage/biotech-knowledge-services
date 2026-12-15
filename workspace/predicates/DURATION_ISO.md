---
id: "pred:DURATION_ISO"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#DURATION_ISO"]
aliases: ["duration iso"]
capabilities: ["get","propose:node.upsert"]
cardDigest: "sha256:1e206e925ea7a51ffc0675fb03d36e4d99a8fad4e202c9639d46513aa2e4aee5"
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
