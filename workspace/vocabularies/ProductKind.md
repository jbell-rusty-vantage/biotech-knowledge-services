---
id: "enum:ProductKind"
kind: "enum"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D6.graphql#L88-L102"]
aliases: ["product kind"]
capabilities: ["get"]
cardDigest: "sha256:82266371d48c271fc15ef173af287cd4fe7c90fc8fd2b9975199279cedb5babf"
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
