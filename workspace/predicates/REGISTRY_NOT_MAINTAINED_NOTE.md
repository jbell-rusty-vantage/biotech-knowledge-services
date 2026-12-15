---
id: "pred:REGISTRY_NOT_MAINTAINED_NOTE"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#REGISTRY_NOT_MAINTAINED_NOTE"]
aliases: ["registry not maintained note"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:07608b83a094f88ca73cbb97974e50c5308a1746a33a48c41362ea11547388d1"
---
# Predicate REGISTRY_NOT_MAINTAINED_NOTE

| | |
| --- | --- |
| id | `pred:REGISTRY_NOT_MAINTAINED_NOTE` |
| kind | **literal** |
| route | **literal** |
| status | registered |
| registrar | [D3](../modules/D3.md) |
| subject types | [RegistrationVersion](../nodes/RegistrationVersion.md) |
| object types | (none) |
| literal forms | `valueString` |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-ST-08`, `Q-D3-18` |

## Typed edge or Assertion only

No object node. The fact is an Assertion with a literal value (`valueString`) about the subject.

## Write route

Proposal kinds: `assertion.literal`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#REGISTRY_NOT_MAINTAINED_NOTE`
