---
id: "rule:compatibility"
kind: "rule"
module: null
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:compatibility.json","release:rules/compatibility.yaml"]
aliases: ["compatibility","capabilities"]
capabilities: ["get"]
cardDigest: "sha256:ac5d4781171df1cba9e147af11d3b341c8feecd2348f9e230e6248d1c3838a08"
---
# Compatibility (biotech-schema-v2.3.0)

Machine form: `compatibility.json` of the release (human form `COMPATIBILITY.md`). What this release supports, disables or leaves to another authority. A disabled or unsupported capability is not advertised.

## Capabilities

| capability | status | reason |
| --- | --- | --- |
| `analytics.gds-aga` | **disabled** | OD-22: optional capability; no required DDL or supported template depends on it |
| `chunk.write` | **unsupported** | the live shared Knowledge Services Enterprise constraints on :Chunk (chunkId, chunkKey, index, text NOT NULL; chunkId/chunkKey unique) conflict with the v2 D9 Chunk shape; they belong to another authority and are not dropped or modified; v2 Chunk writes are unsupported in this release |
| `graphql.mutations` | **unsupported** | L2 (OD-02): no Mutation root; writes go through the native executor |
| `legacy.nodes` | **present-excluded** | LegacyV0 / LegacyV0_<Label> nodes, MIGRATED_FROM edges and legacy: qualifiers exist after the migration; they are excluded from the consumer projection, typed reads and catalog templates |
| `vectors.native` | **disabled** | OD-44: ddl/optional.cypher records the text-embedding-3-small/1536/cosine profile; not created or served in this release; the catalog templates that need the vector index (D9/Q-D9-20#vector, QP/P-04a) are unsupported with requires: [vectors.native] and excluded from the supported count |

## Supported matrix

| component | supported |
| --- | --- |
| apoc | APOC Core (required: DateTime projection in @neo4j/graphql reads); APOC Extended not required |
| cypher | Cypher 5 (a CYPHER 5 prefix is allowed; CYPHER 25 is not used) |
| gds | optional (OD-22); no required DDL or supported template depends on it |
| graphqlJs | 16.14.2 |
| neo4j | {"enterpriseEvaluation":"neo4j:5.26-enterprise (NEO4J_ACCEPT_LICENSE_AGREEMENT=eval) for Enterprise-only DDL","target":"Neo4j 5.27-aura Enterprise (Aura database neo4j, S0-INVENTORY)","tested":"Neo4j 5.26.31 community (disposable docker neo4j:5.26-community)"} |
| neo4jGraphql | 7.6.3 |
| node | >=22 |

## Live constraints owned by another authority (not dropped, not modified)

| label | constraints | owner | decision |
| --- | --- | --- | --- |
| `Chunk` | chunkId NOT NULL, chunkKey NOT NULL, index NOT NULL, text NOT NULL, chunkId UNIQUE, chunkKey UNIQUE | shared Knowledge Services ingestion | kept; v2 Chunk writes unsupported |
| `Document` | document_* constraints (live) | shared Knowledge Services ingestion | kept; Document nodes are tag-only LegacyV0 (original label kept) |
| `DocumentTextVersion` | live KS constraints | shared Knowledge Services ingestion | kept; not a v2 label |
| `Segmentation` | live KS constraints | shared Knowledge Services ingestion | kept; not a v2 label |

## Read compatibility

{"changeClass":"minor-additive","ddlDelta":"v2.3.0 against v2.2.0: uid uniqueness constraints for the four D14 labels and relationship-property indexes for the D14 relationship types, all generated from the SDL and idempotent (IF NOT EXISTS); no existing statement changed; ddl.json otherwise differs only in its release binding (releaseId, schemaDigest)","rule":"biotech-schema-v2.3.0 adds module D14 (labels ModelVersion, DataAssetVersion, BenchmarkVersion, EvaluationResult and ten relationship types, of which DEVELOPED_BY, DATA_PROVIDED_BY, MODEL_DISTRIBUTED_BY and DESIGNED_WITH_MODEL touch existing labels) and additive enum values on kernel AssessmentKind, D2 MolecularEntityKind, D7 OrganizationKind and D13 EventKind / EventRole. No existing label, relationship type, required field, field type or enum value of v2.2.0 is removed or changed. Readers bound to v2.2.0 keep working against a graph installed at v2.3.0 except that they do not see D14 records and must accept the new output enum values where they switch exhaustively (GraphQL clients treat a new output enum value as dangerous, not breaking). Writers and the migrator require an exact schemaReleaseDigest match with the installed KsReleaseMarker, so a v2.2.0 writer refuses a v2.3.0 graph and a release upgrade re-stamps the marker. An incompatible change would require biotech-schema-v3.0.0.","schemaDigestEqualToParent":false,"schemaReleaseDigestRule":"always differs from the parent release (release.json content differs); r…
