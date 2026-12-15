---
id: "union:StatingRecord"
kind: "union"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D3.graphql#L404-L404"]
aliases: ["stating record"]
capabilities: ["get","neighbors"]
cardDigest: "sha256:26322463492dba447dfa4959b37b1b3f70abb286b5550599b54f8f69790bbd82"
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
