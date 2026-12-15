---
id: "pred:MAX_DAILY_SUPPLEMENTAL_AMOUNT"
kind: "predicate"
module: null
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#MAX_DAILY_SUPPLEMENTAL_AMOUNT"]
aliases: ["max daily supplemental amount"]
capabilities: ["get"]
cardDigest: "sha256:86b749a40b1c2df75f1e48cc07f3d8594d94c7d2d02f347365ba98051aee5235"
---
# Predicate MAX_DAILY_SUPPLEMENTAL_AMOUNT

| | |
| --- | --- |
| id | `pred:MAX_DAILY_SUPPLEMENTAL_AMOUNT` |
| kind | **retired** |
| route | **alias** |
| status | alias-of:CALCULATED_DAILY_MAX_INTAKE |
| registrar | (none) |
| subject types | (none) |
| object types | (none) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

Alias of [CALCULATED_DAILY_MAX_INTAKE](CALCULATED_DAILY_MAX_INTAKE.md): re-key to the target before ingest (`predicateAliases`).

## Write route

No ordinary proposal writes this predicate. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#MAX_DAILY_SUPPLEMENTAL_AMOUNT`
