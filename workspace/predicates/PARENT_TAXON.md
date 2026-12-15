---
id: "pred:PARENT_TAXON"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#PARENT_TAXON"]
aliases: ["parent taxon"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:cf1adac2e01eea9c177defe05b6e518d8a9031b0d2a6e6fe5d0e9a8db06a1728"
---
# Predicate PARENT_TAXON

| | |
| --- | --- |
| id | `pred:PARENT_TAXON` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D1](../modules/D1.md) |
| subject types | [Taxon](../nodes/Taxon.md) |
| object types | [Taxon](../nodes/Taxon.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D1-11`, `Q-D1-14`, `Q-D1-15` |

## Typed edge or Assertion only

A typed edge exists: [PARENT_TAXON](../relationships/PARENT_TAXON.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'PARENT_TAXON'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#PARENT_TAXON`
