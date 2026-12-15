---
id: "pred:RATES_CLAIM"
kind: "predicate"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#RATES_CLAIM"]
aliases: ["rates claim","STATES_REGULATORY_STATUS","states regulatory status"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:b02331eb5de3a143db8eba0cbef10bdf87fa7f88b0e52fd73e1bf10ee5731c83"
---
# Predicate RATES_CLAIM

| | |
| --- | --- |
| id | `pred:RATES_CLAIM` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [K](../modules/K.md) |
| subject types | [Claim](../nodes/Claim.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | [STATES_REGULATORY_STATUS](STATES_REGULATORY_STATUS.md) |
| questions | `CQ-MF-06`, `Q-D4-08`, `Q-D8-02`, `Q-D8-03`, `Q-D8-05`, `Q-D8-08`, `Q-D8-16`, `Q-D8-18`, `Q-D8-21`, `Q-D8-23`, `Q-K-23`, `Q-K-27` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#RATES_CLAIM`
