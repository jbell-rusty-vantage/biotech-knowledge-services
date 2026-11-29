---
id: "pred:MODEL_DISTRIBUTED_BY"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#MODEL_DISTRIBUTED_BY"]
aliases: ["model distributed by"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:c2323fd8d662196001194ff0474d5957e2782b06827b545cd6fec26692794408"
---
# Predicate MODEL_DISTRIBUTED_BY

| | |
| --- | --- |
| id | `pred:MODEL_DISTRIBUTED_BY` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D14](../modules/D14.md) |
| subject types | [ModelVersion](../nodes/ModelVersion.md) |
| object types | [Organization](../nodes/Organization.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D14-06`, `Q-D14-11` |

## Typed edge or Assertion only

A typed edge exists: [MODEL_DISTRIBUTED_BY](../relationships/MODEL_DISTRIBUTED_BY.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'MODEL_DISTRIBUTED_BY'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#MODEL_DISTRIBUTED_BY`
