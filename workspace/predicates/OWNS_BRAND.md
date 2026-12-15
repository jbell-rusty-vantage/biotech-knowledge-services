---
id: "pred:OWNS_BRAND"
kind: "predicate"
module: "D7"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:vocabularies/predicates.yaml#OWNS_BRAND"]
aliases: ["owns brand"]
capabilities: ["get","neighbors","propose:edge.assert"]
cardDigest: "sha256:d2f782deea3abc8d9c0575b5fde8ab3735aa6b9a93722d6c26ca3645a3048d04"
---
# Predicate OWNS_BRAND

| | |
| --- | --- |
| id | `pred:OWNS_BRAND` |
| kind | **authorizing** |
| route | **typed-edge** |
| status | registered |
| registrar | [D7](../modules/D7.md) |
| subject types | [Organization](../nodes/Organization.md) |
| object types | [Brand](../nodes/Brand.md) |
| literal forms | (none) |
| qualifiers | (none) |
| aliases | (none) |
| questions | `CQ-CL-05`, `CQ-EC-02`, `CQ-RC-06`, `Q-D5-01`, `Q-D5-04`, `Q-D5-06`, `Q-D5-08`, `Q-D5-13`, `Q-D5-14`, `Q-D5-20`, `Q-D5-22`, `Q-D5-23`, `Q-D7-06`, `Q-D7-10`, `Q-D7-11`, `Q-D7-19`, `Q-D9-02` |

## Typed edge or Assertion only

A typed edge exists: [OWNS_BRAND](../relationships/OWNS_BRAND.md) (asserted). Each stored edge is authorized by one Assertion with `predicate: 'OWNS_BRAND'` (`r.assertionUid`), which carries status, validity and evidence.

## Write route

Proposal kinds: `edge.assert`. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#OWNS_BRAND`
