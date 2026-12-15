---
id: "pred:INPUT_PLATFORMS"
kind: "predicate"
module: "D4"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#INPUT_PLATFORMS"]
aliases: ["input platforms","AlgorithmVersion.inputPlatforms","algorithmversion.inputplatforms"]
capabilities: ["get","propose:node.upsert"]
cardDigest: "sha256:f4d2b879ddb8f7cf4217f805f3619b4d2416c68406dea1c0062bc1519cf04e50"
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
