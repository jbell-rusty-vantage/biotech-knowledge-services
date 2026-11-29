---
id: "pred:INPUT_PLATFORMS"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#INPUT_PLATFORMS"]
aliases: ["input platforms","AlgorithmVersion.inputPlatforms","algorithmversion.inputplatforms"]
capabilities: ["get","propose:node.upsert"]
cardDigest: "sha256:2cfe1f7abe48ff806c6be646121c171f8050b6204df74229738eb1c46c9071ef"
---
# Predicate INPUT_PLATFORMS

| | |
| --- | --- |
| id | `pred:INPUT_PLATFORMS` |
| kind | **field** |
| route | **field** |
| status | registered |
| registrar | [D4](../modules/D4.md) |
| subject types | [AlgorithmVersion](../nodes/AlgorithmVersion.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | [AlgorithmVersion.inputPlatforms](AlgorithmVersion.inputPlatforms.md) |
| questions | (none) |

## Typed edge or Assertion only

FIELD predicate: an Assertion certifying a node field (`AlgorithmVersion.inputPlatforms`); the value is written to the node and the Assertion carries its evidence.

## Write route

Proposal kinds: `node.upsert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#INPUT_PLATFORMS`
