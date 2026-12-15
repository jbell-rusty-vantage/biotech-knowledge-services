---
id: "pred:HAS_ACTIVE_MOIETY"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_ACTIVE_MOIETY"]
aliases: ["has active moiety"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:a3393972234c824f854f2418fe3799bf37fa38a9ba995f5a58eb7d072e46f731"
---
# Predicate HAS_ACTIVE_MOIETY

| | |
| --- | --- |
| id | `pred:HAS_ACTIVE_MOIETY` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D1](../modules/D1.md) |
| subject types | [ChemicalSubstance](../nodes/ChemicalSubstance.md) |
| object types | [ChemicalSubstance](../nodes/ChemicalSubstance.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D1-01`, `Q-D1-03`, `Q-D1-04`, `Q-D1-05`, `Q-D1-24`, `Q-D10-07`, `Q-D10-11`, `Q-D11-09` |

## Typed edge or Assertion only

A typed edge exists: [HAS_ACTIVE_MOIETY](../relationships/HAS_ACTIVE_MOIETY.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'HAS_ACTIVE_MOIETY'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#HAS_ACTIVE_MOIETY`
