---
id: "pred:MODEL_DISTRIBUTED_BY"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#MODEL_DISTRIBUTED_BY"]
aliases: ["model distributed by"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:2da111b0375a8e0edeb17781db78617b4d865e8211e7bc0d247d034b3ecc0936"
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
