---
id: "pred:TRAINED_ON"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#TRAINED_ON"]
aliases: ["trained on"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:f51c41314f6fa6c4ed9b3fd6041216d61ca4b8b2c9fe653aa5849f2d83c22f5f"
---
# Predicate TRAINED_ON

| | |
| --- | --- |
| id | `pred:TRAINED_ON` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D14](../modules/D14.md) |
| subject types | [ModelVersion](../nodes/ModelVersion.md) |
| object types | [DataAssetVersion](../nodes/DataAssetVersion.md) |
| literal forms | (none) |
| qualifiers | `dataRole`, `contributionMode` |
| aliases | (none) |
| questions | `Q-D14-03`, `Q-D14-05` |

## Typed edge or Assertion only

A typed edge exists: [TRAINED_ON](../relationships/TRAINED_ON.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'TRAINED_ON'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#TRAINED_ON`
