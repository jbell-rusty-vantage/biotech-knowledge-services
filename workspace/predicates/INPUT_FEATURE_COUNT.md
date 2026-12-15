---
id: "pred:INPUT_FEATURE_COUNT"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#INPUT_FEATURE_COUNT"]
aliases: ["input feature count","AlgorithmVersion.inputFeatureCount","algorithmversion.inputfeaturecount"]
capabilities: ["get","propose:node.upsert"]
cardDigest: "sha256:93bfa000bf2b2018333aa11aada13c0d50bef3658f8bb366027c28f4dc296db4"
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
