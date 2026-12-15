---
id: "pred:AFFECTS_ORGAN"
kind: "predicate"
module: "D2"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#AFFECTS_ORGAN"]
aliases: ["affects organ"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:eecd227cd358930bc5aca4f8cfededfae2da3008fbf23839b6d0ba45b6cde41f"
---
# Predicate AFFECTS_ORGAN

| | |
| --- | --- |
| id | `pred:AFFECTS_ORGAN` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D2](../modules/D2.md) |
| subject types | [Condition](../nodes/Condition.md), [Mechanism](../nodes/Mechanism.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#AFFECTS_ORGAN`
