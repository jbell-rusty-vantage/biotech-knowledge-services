---
id: "union:ContentSponsor"
kind: "union"
module: "D9"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D9.graphql#L157-L157"]
aliases: ["content sponsor"]
capabilities: ["get","neighbors"]
cardDigest: "sha256:ed5f81b014a5a7e61bde52f97e3435d81e83c83cd469494d6ae3b96c7da30c22"
---
# Union ContentSponsor

Who sponsors a work: the legal organization when the read or note names it, else the brand it names ('AG1', 'LMNT').

Id `union:ContentSponsor` · module [D9](../modules/D9.md) · 2 members · raw SDL [sdl:ContentSponsor](../sdl/ContentSponsor.graphql)

## Members

- [Organization](../nodes/Organization.md) — Purpose: an organized body as an enduring identity — company, legal entity, corporate group, fund vehicle, university,…
- [Brand](../nodes/Brand.md) — Purpose: a name under which products, services, clinics or media are presented ('Tru Niagen', 'InsideTracker', a clinic…

## Used by

- [MediaWork](../nodes/MediaWork.md).`sponsors`
