---
id: "pred:ORGANIZATION_RENAMED"
kind: "predicate"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:vocabularies/predicates.yaml#ORGANIZATION_RENAMED"]
aliases: ["organization renamed"]
capabilities: ["get"]
cardDigest: "sha256:15254b3b31a676e0a1ac546ae4bdd8eb561c3da2d9cfc90ad1832cbb60939c06"
---
# Predicate ORGANIZATION_RENAMED

| | |
| --- | --- |
| id | `pred:ORGANIZATION_RENAMED` |
| kind | **retired** |
| route | **alias** |
| status | alias-of:FORMER_NAME |
| registrar | [D8](../modules/D8.md) |
| subject types | [Organization](../nodes/Organization.md) |
| object types | (none) |
| literal forms |  |
| qualifiers | (none) |
| aliases | (none) |
| questions | (none) |

## Typed edge or Assertion only

Alias of [FORMER_NAME](FORMER_NAME.md): re-key to the target before ingest (`predicateAliases`).

## Write route

No ordinary proposal writes this predicate. Rules: [ingestion-rules](../rules/ingestion-rules.md).

## Source definition

- `release:vocabularies/predicates.yaml#ORGANIZATION_RENAMED`
