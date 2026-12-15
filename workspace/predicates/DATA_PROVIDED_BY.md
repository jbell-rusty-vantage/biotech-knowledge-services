---
id: "pred:DATA_PROVIDED_BY"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#DATA_PROVIDED_BY"]
aliases: ["data provided by"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:eb3aecb45e78a02314ca8a25a849949f36202b93666fffe5253561f6016ca6d5"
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
