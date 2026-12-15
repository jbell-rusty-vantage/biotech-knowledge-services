---
id: "union:StudyParty"
kind: "union"
module: "D3"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D3.graphql#L410-L410"]
aliases: ["study party"]
capabilities: ["get","neighbors"]
cardDigest: "sha256:19b3f8d80e5cb8a4e403c628a9f8c1338a41996cfdae4b24d0775cf293ad2a05"
---
# Union StudyParty

Who or what holds a role toward a study: a D7 Organization, a D7 Person (sponsor-investigator: NCT04313634 lead sponsor 'Sundeep Khosla, M.D.'; investigators) or a D7 Award (FUNDING_AWARD).

Id `union:StudyParty` · module [D3](../modules/D3.md) · 3 members · raw SDL [sdl:StudyParty](../sdl/StudyParty.graphql)

## Members

- [Organization](../nodes/Organization.md) — Purpose: an organized body as an enduring identity — company, legal entity, corporate group, fund vehicle, university,…
- [Person](../nodes/Person.md) — Purpose: a natural person who is a public actor in sourced material — officer, director, founder, investor, author, inv…
- [Award](../nodes/Award.md) — Purpose: one funding award — grant, contract, sponsored research agreement, prize, in-kind award — as the join point be…

## Used by

- [Study](../nodes/Study.md).`roles`
