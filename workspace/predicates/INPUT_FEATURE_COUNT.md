---
id: "pred:INPUT_FEATURE_COUNT"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#INPUT_FEATURE_COUNT"]
aliases: ["input feature count","AlgorithmVersion.inputFeatureCount","algorithmversion.inputfeaturecount"]
capabilities: ["get","propose:node.upsert"]
cardDigest: "sha256:71404140f11e1b6850a3ba27a7e13a1b5324e1d50505c5bd67051725e77e5737"
---
# Predicate INPUT_FEATURE_COUNT

| | |
| --- | --- |
| id | `pred:INPUT_FEATURE_COUNT` |
| kind | **field** |
| route | **field** |
| status | registered |
| registrar | [D4](../modules/D4.md) |
| subject types | [AlgorithmVersion](../nodes/AlgorithmVersion.md) |
| object types | (none) |
| literal forms | `valueNumber` |
| qualifiers | (none) |
| aliases | [AlgorithmVersion.inputFeatureCount](AlgorithmVersion.inputFeatureCount.md) |
| questions | (none) |

## Typed edge or Assertion only

FIELD predicate: an Assertion certifying a node field (`AlgorithmVersion.inputFeatureCount`); the value is written to the node and the Assertion carries its evidence.

## Write route

Proposal kinds: `node.upsert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#INPUT_FEATURE_COUNT`
