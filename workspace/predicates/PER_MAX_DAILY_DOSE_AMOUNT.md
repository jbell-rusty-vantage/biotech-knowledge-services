---
id: "pred:PER_MAX_DAILY_DOSE_AMOUNT"
kind: "predicate"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#PER_MAX_DAILY_DOSE_AMOUNT"]
aliases: ["per max daily dose amount"]
capabilities: ["get"]
cardDigest: "sha256:97ec24c365ca60e3735926e439fbcca49e66a59a1bdf7d4e41de0411858b36be"
---
# Predicate PER_MAX_DAILY_DOSE_AMOUNT

| | |
| --- | --- |
| id | `pred:PER_MAX_DAILY_DOSE_AMOUNT` |
| kind | **retired** |
| route | **alias** |
| status | alias-of:CALCULATED_DAILY_MAX_INTAKE |
| registrar | [D1](../modules/D1.md) |
| subject types | [LabelVersion](../nodes/LabelVersion.md) |
| object types | [ChemicalSubstance](../nodes/ChemicalSubstance.md), [Constituent](../nodes/Constituent.md), [IngredientMaterial](../nodes/IngredientMaterial.md) |
| literal forms |  |
| qualifiers | (none) |
| aliases | (none) |
| questions | `Q-D1-02`, `Q-D1-03`, `Q-D1-05`, `Q-D1-19` |

## Typed edge or Assertion only

Alias of [CALCULATED_DAILY_MAX_INTAKE](CALCULATED_DAILY_MAX_INTAKE.md): re-key to the target before ingest (`predicateAliases`).

## Write route

No ordinary proposal writes this predicate. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#PER_MAX_DAILY_DOSE_AMOUNT`
