---
id: "enum:OrganizationKind"
kind: "enum"
module: "D7"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D7.graphql#L148-L168"]
aliases: ["organization kind"]
capabilities: ["get"]
cardDigest: "sha256:d87581227ae2e0518d6f4a816c1c7d99f9416932dff17489695f2037363eb03d"
---
# Enum OrganizationKind

Coarse, filterable kind of organization (trimmed from the pinned 37-value OrganizationType). Never a role (pinned INV-009): what an organization does for a product, study or event is an edge in the domain that asks.

Id `enum:OrganizationKind` · module [D7](../modules/D7.md) · 17 values · used by 1 fields · raw SDL [sdl:OrganizationKind](../sdl/OrganizationKind.graphql)

## Values (17)

| value | description |
| --- | --- |
| `BIOTECH_OR_PHARMA` |  |
| `SUPPLEMENT_OR_CONSUMER_HEALTH` |  |
| `FOOD_OR_BEVERAGE` |  |
| `DIAGNOSTICS_OR_DEVICE` |  |
| `CONTRACT_SERVICE_PROVIDER` |  |
| `TESTING_OR_CERTIFICATION_BODY` |  |
| `CLINIC_OR_HEALTHCARE_PROVIDER` |  |
| `RETAILER_OR_MARKETPLACE` |  |
| `MEDIA_OR_CREATOR_BUSINESS` |  |
| `INVESTOR_OR_FUND` |  |
| `ACADEMIC_OR_RESEARCH_INSTITUTE` |  |
| `NONPROFIT_OR_FOUNDATION` |  |
| `GOVERNMENT_OR_REGULATOR` |  |
| `TRADE_OR_PROFESSIONAL_ASSOCIATION` |  |
| `TECHNOLOGY_OR_AI_DEVELOPER` | Builds AI or computational models as a main activity (biotech-schema-v2.3.0, R-BC1); its business model is a BUSINESS_MODEL_STATED Assertion, never a kind. |
| `COMPUTE_OR_CLOUD_PROVIDER` | Supplies compute or cloud infrastructure (biotech-schema-v2.3.0, R-BC1). |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Organization](../nodes/Organization.md).`organizationKind`
