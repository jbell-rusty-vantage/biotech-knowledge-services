---
id: "union:ContentSponsor"
kind: "union"
module: "D9"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D9.graphql#L157-L157"]
aliases: ["content sponsor"]
capabilities: ["get","neighbors"]
cardDigest: "sha256:f8adfd8d84470e75f500525c5c430ef7c66b72545ca6d7d6d7cc520e3fe7bfee"
---
# Union ContentSponsor

Who sponsors a work: the legal organization when the read or note names it, else the brand it names ('AG1', 'LMNT').

Id `union:ContentSponsor` · module [D9](../modules/D9.md) · 2 members · raw SDL [sdl:ContentSponsor](../sdl/ContentSponsor.graphql)

## Members

- [Organization](../nodes/Organization.md) — Purpose: an organized body as an enduring identity — company, legal entity, corporate group, fund vehicle, university,…
- [Brand](../nodes/Brand.md) — Purpose: a name under which products, services, clinics or media are presented ('Tru Niagen', 'InsideTracker', a clinic…

## Used by

- [MediaWork](../nodes/MediaWork.md).`sponsors`
