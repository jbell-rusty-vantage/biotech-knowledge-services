---
id: "pred:DECLARATION_STOICHIOMETRY_CHECK"
kind: "predicate"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#DECLARATION_STOICHIOMETRY_CHECK"]
aliases: ["declaration stoichiometry check"]
capabilities: ["get"]
cardDigest: "sha256:a9629385c04758bf7e23e57d0f68f0896f44ada52fce760c867dc3111f75f769"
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
