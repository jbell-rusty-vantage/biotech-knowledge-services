---
id: "pred:DATA_PROVIDED_BY"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#DATA_PROVIDED_BY"]
aliases: ["data provided by"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:e632efc09f496bd6e9b56a149da7ae0aef03c900ea57bd1066d3e0514137fe8c"
---
# Predicate DATA_PROVIDED_BY

| | |
| --- | --- |
| id | `pred:DATA_PROVIDED_BY` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D14](../modules/D14.md) |
| subject types | [DataAssetVersion](../nodes/DataAssetVersion.md) |
| object types | [Organization](../nodes/Organization.md) |
| literal forms | (none) |
| qualifiers | `providerRole`, `contributionMode` |
| aliases | (none) |
| questions | `Q-D14-05`, `Q-D14-06` |

## Typed edge or Assertion only

A typed edge exists: [DATA_PROVIDED_BY](../relationships/DATA_PROVIDED_BY.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'DATA_PROVIDED_BY'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#DATA_PROVIDED_BY`
