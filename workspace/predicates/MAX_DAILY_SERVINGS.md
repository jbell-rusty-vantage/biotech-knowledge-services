---
id: "pred:MAX_DAILY_SERVINGS"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#MAX_DAILY_SERVINGS"]
aliases: ["max daily servings"]
capabilities: ["get","propose:node.upsert"]
cardDigest: "sha256:476158fd2f7a8e0109f682b2d91a17a573614ff480e30db2a2c75ae337d107d4"
---
# Predicate MAX_DAILY_SERVINGS

| | |
| --- | --- |
| id | `pred:MAX_DAILY_SERVINGS` |
| kind | **field** |
| route | **field** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [LabelVersion](../nodes/LabelVersion.md) |
| object types | (none) |
| literal forms | `valueNumber` |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

FIELD predicate: an Assertion certifying a node field (`LabelVersion.maxDailyServings`); the value is written to the node and the Assertion carries its evidence.

## Write route

Proposal kinds: `node.upsert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#MAX_DAILY_SERVINGS`
