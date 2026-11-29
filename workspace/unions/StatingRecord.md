---
id: "union:StatingRecord"
kind: "union"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D3.graphql#L398-L398"]
aliases: ["stating record"]
capabilities: ["get","neighbors"]
cardDigest: "sha256:752ab5eaaebe5e605b919185fe4a41ea210a7e33690888b2a2fe73cb239ece2f"
---
# Union StatingRecord

The two kinds of record that state a per-source study element.

Id `union:StatingRecord` · module [D3](../modules/D3.md) · 2 members · raw SDL [sdl:StatingRecord](../sdl/StatingRecord.graphql)

## Members

- [RegistrationVersion](../nodes/RegistrationVersion.md) — Purpose: one version of one registration as a registry stated it at a point in valid time — status, enrollment (actual…
- [Publication](../nodes/Publication.md) — Purpose: one scholarly work or one version of it — journal article, preprint version, systematic review version, protoc…

## Used by

- [StudyArm](../nodes/StudyArm.md).`statedIn`
- [StudyPopulation](../nodes/StudyPopulation.md).`statedIn`
- [OutcomeDefinition](../nodes/OutcomeDefinition.md).`statedIn`
- [StudyResult](../nodes/StudyResult.md).`statedIn`
