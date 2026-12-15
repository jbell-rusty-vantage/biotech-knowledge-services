---
id: "pred:DERIVED_FROM_MODEL"
kind: "predicate"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#DERIVED_FROM_MODEL"]
aliases: ["derived from model"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:7971b4161a050a8209fc332582208c7477039f012a96e8b4a49aae15082e1fbf"
---
# Predicate DERIVED_FROM_MODEL

| | |
| --- | --- |
| id | `pred:DERIVED_FROM_MODEL` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D14](../modules/D14.md) |
| subject types | [ModelVersion](../nodes/ModelVersion.md) |
| object types | [ModelVersion](../nodes/ModelVersion.md) |
| literal forms | (none) |
| qualifiers | `derivationKind` |
| aliases | (none) |
| questions | `Q-D14-03`, `Q-D14-12` |

## Typed edge or Assertion only

A typed edge exists: [DERIVED_FROM_MODEL](../relationships/DERIVED_FROM_MODEL.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'DERIVED_FROM_MODEL'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#DERIVED_FROM_MODEL`
