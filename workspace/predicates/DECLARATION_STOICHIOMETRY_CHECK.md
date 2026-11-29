---
id: "pred:DECLARATION_STOICHIOMETRY_CHECK"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#DECLARATION_STOICHIOMETRY_CHECK"]
aliases: ["declaration stoichiometry check"]
capabilities: ["get"]
cardDigest: "sha256:642ded0979799b2abf034c9a015374fa737104632ccbe24f951e084f80585abf"
---
# Predicate DECLARATION_STOICHIOMETRY_CHECK

| | |
| --- | --- |
| id | `pred:DECLARATION_STOICHIOMETRY_CHECK` |
| kind | **computation** |
| route | **computation** |
| status | registered |
| registrar | [D6](../modules/D6.md) |
| subject types | [LabelVersion](../nodes/LabelVersion.md) |
| object types | [ChemicalSubstance](../nodes/ChemicalSubstance.md), [Constituent](../nodes/Constituent.md), [Taxon](../nodes/Taxon.md) |
| literal forms | `valueBoolean` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D1-20` |

## Typed edge or Assertion only

Computation predicate: produced by a registered derivation rule / trusted job, never by an ordinary proposal; it is not source evidence.

## Write route

No ordinary proposal writes this predicate. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#DECLARATION_STOICHIOMETRY_CHECK`
