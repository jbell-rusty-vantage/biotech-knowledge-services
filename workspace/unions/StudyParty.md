---
id: "union:StudyParty"
kind: "union"
module: "D3"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D3.graphql#L404-L404"]
aliases: ["study party"]
capabilities: ["get","neighbors"]
cardDigest: "sha256:613fcd498181483133f49e418c58a532930092bbf7cc0a1ee668cadb339aa1b7"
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
