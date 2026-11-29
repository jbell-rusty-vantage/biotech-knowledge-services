---
id: "pred:MAX_DAILY_SERVINGS"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#MAX_DAILY_SERVINGS"]
aliases: ["max daily servings"]
capabilities: ["get","propose:node.upsert"]
cardDigest: "sha256:58bf7694b4f73eb023a9f336f1624004d7e6ebd3a325c5b27208e8bd5cb434e4"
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
