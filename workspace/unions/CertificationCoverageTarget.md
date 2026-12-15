---
id: "union:CertificationCoverageTarget"
kind: "union"
module: "D8"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D8.graphql#L352-L352"]
aliases: ["certification coverage target"]
capabilities: ["get","neighbors"]
cardDigest: "sha256:aa7a0d914c5e9c25d7eb0e260115c3d0cfc9d4a651aa076e04dc4da829775ee7"
---
# Union CertificationCoverageTarget

What a certification listing covers. 3 members. A facility-level listing (GMP registration) covers no typed target until Facility is promoted (OQ-D8-03): its facility stays in scopeVerbatim and the operator is predicate-only LISTING_COVERS_FACILITY_OF (05 predicateOnly).

Id `union:CertificationCoverageTarget` · module [D8](../modules/D8.md) · 3 members · raw SDL [sdl:CertificationCoverageTarget](../sdl/CertificationCoverageTarget.graphql)

## Members

- [Product](../nodes/Product.md) — Purpose: the enduring marketed concept behind every variant, package and listing ("Tru Niagen", "AG1", "Big Mac"): what…
- [ProductVariant](../nodes/ProductVariant.md) — Purpose: a consumer-distinguishable realization of a Product — strength per unit, dosage form, flavor or jurisdiction (…
- [Lot](../nodes/Lot.md) — Purpose: one production lot (batch) of one product or variant — the join key for "is the thing I hold real and lawful":…

## Used by

- [CertificationListing](../nodes/CertificationListing.md).`covers`
