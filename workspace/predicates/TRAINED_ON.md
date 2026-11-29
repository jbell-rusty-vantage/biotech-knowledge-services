---
id: "pred:TRAINED_ON"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#TRAINED_ON"]
aliases: ["trained on"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:ac2d3774e4655ba960961d5ecf4b1d64e118a2158cc4fa70d2d5f256773150af"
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
