---
id: "pred:DEVELOPED_BY"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#DEVELOPED_BY"]
aliases: ["developed by"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:42340c4bf46f97554462fe7bc6d9f669c72928c8acf2770c4b3ac423c97be722"
---
# Predicate DEVELOPED_BY

| | |
| --- | --- |
| id | `pred:DEVELOPED_BY` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D14](../modules/D14.md) |
| subject types | [ModelVersion](../nodes/ModelVersion.md) |
| object types | [Organization](../nodes/Organization.md), [Person](../nodes/Person.md) |
| literal forms | (none) |
| qualifiers | `developerRole` |
| aliases | (none) |
| questions | `Q-D14-01`, `Q-D14-03`, `Q-D14-06` |

## Typed edge or Assertion only

A typed edge exists: [DEVELOPED_BY](../relationships/DEVELOPED_BY.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'DEVELOPED_BY'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#DEVELOPED_BY`
