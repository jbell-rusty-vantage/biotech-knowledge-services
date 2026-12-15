---
id: "pred:USE_CONSTRAINED_IN"
kind: "predicate"
module: "D5"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#USE_CONSTRAINED_IN"]
aliases: ["use constrained in"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:6ba2ae540b4fee737dde92ec0290dcf6c88198c6dbea893d070e8c42a4371c57"
---
# Predicate USE_CONSTRAINED_IN

| | |
| --- | --- |
| id | `pred:USE_CONSTRAINED_IN` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D5](../modules/D5.md) |
| subject types | (none) |
| object types | [Condition](../nodes/Condition.md) |
| literal forms | `valueString` |
| qualifiers | `jurisdiction`, `population`, `route`, `section`, `window` · required `population` |
| aliases | (none) |
| questions | `Q-D11-11`, `Q-D5-03`, `Q-D5-11`, `Q-D5-16`, `Q-D5-17`, `Q-D5-21`, `Q-D5-23`, `Q-D5-24`, `Q-D5-26` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#USE_CONSTRAINED_IN`
