---
id: "pred:CORRECTS"
kind: "predicate"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#CORRECTS"]
aliases: ["corrects"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:58be6043e4596c08c591aa0fdcfb1b8aafc81d35f9a460f02173c22d8866a58a"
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
