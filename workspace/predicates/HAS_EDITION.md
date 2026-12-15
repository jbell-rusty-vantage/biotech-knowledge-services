---
id: "pred:HAS_EDITION"
kind: "predicate"
module: "D5"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#HAS_EDITION"]
aliases: ["has edition"]
capabilities: ["get","neighbors","propose:state.attach"]
cardDigest: "sha256:be17954edd1686a5c238362a73cf1aa3010a0d1c38ff066968c88d440ed0b801"
---
# Predicate HAS_EDITION

| | |
| --- | --- |
| id | `pred:HAS_EDITION` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D5](../modules/D5.md) |
| subject types | [Protocol](../nodes/Protocol.md) |
| object types | [ProtocolEdition](../nodes/ProtocolEdition.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-PR-01`, `Q-D5-10`, `Q-D5-13`, `Q-D5-24` |

## Typed edge or Assertion only

A typed edge exists: [HAS_EDITION](../relationships/HAS_EDITION.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'HAS_EDITION'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `state.attach`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#HAS_EDITION`
