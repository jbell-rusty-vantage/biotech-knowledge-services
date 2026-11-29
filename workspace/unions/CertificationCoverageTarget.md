---
id: "union:CertificationCoverageTarget"
kind: "union"
module: "D8"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D8.graphql#L352-L352"]
aliases: ["certification coverage target"]
capabilities: ["get","neighbors"]
cardDigest: "sha256:eb259c40c2e50cef3cf06a7ed7c659bf32665ca9706ac29662375fc4a5f1414c"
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
