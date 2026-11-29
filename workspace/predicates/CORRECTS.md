---
id: "pred:CORRECTS"
kind: "predicate"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#CORRECTS"]
aliases: ["corrects"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:231e9f4c4aec7e08e9616902de0fb7759a1115d6164d5e26996607cb859d5be7"
---
# Predicate CORRECTS

| | |
| --- | --- |
| id | `pred:CORRECTS` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [K](../modules/K.md) |
| subject types | [ChemicalSubstance](../nodes/ChemicalSubstance.md) |
| object types | (none) |
| literal forms | `valueNumber` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D9-04`, `Q-D9-05` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueNumber`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#CORRECTS`
