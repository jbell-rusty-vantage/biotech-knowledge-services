---
id: "pred:REGISTRY_NOT_MAINTAINED_NOTE"
kind: "predicate"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#REGISTRY_NOT_MAINTAINED_NOTE"]
aliases: ["registry not maintained note"]
capabilities: ["get","propose:assertion.literal"]
cardDigest: "sha256:2640ee65bc54f061d9d62d2fa1b5113fe8739f41545f9d2b8ac210cbfb1447f0"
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
