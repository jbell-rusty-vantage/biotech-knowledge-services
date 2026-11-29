---
id: "enum:ProductKind"
kind: "enum"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D6.graphql#L88-L102"]
aliases: ["product kind"]
capabilities: ["get"]
cardDigest: "sha256:4433b2e6c46ee61608d0c3766478ba3b63e5c7384c3fc77ea49f7447b4f6f6f1"
---
# Enum ProductKind

What kind of thing is sold. Replaces the pinned ProductKind (adds PREPARED_FOOD, SERVICE; drops BIOLOGIC, which is D8/D3 territory). The pinned drug-pipeline ProductStatus is not used by D6 (market status is assertions on offers and packages).

Id `enum:ProductKind` · module [D6](../modules/D6.md) · 12 values · used by 1 fields · raw SDL [sdl:ProductKind](../sdl/ProductKind.graphql)

## Values (12)

| value | description |
| --- | --- |
| `DIETARY_SUPPLEMENT` |  |
| `CONVENTIONAL_FOOD` |  |
| `PREPARED_FOOD` |  |
| `BEVERAGE` |  |
| `OTC_DRUG` |  |
| `PRESCRIPTION_DRUG` | A prescription drug product with a labeler of record (R-88); prescription-only status is a D8 LegalStatus (PRESCRIPTION_ONLY), scoped by jurisdiction. |
| `CONSUMER_DEVICE` |  |
| `MEDICAL_DEVICE` |  |
| `DIAGNOSTIC_TEST_SERVICE` |  |
| `SERVICE` |  |
| `COSMETIC` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Product](../nodes/Product.md).`productKind`
