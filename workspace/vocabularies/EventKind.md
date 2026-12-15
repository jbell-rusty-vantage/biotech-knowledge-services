---
id: "enum:EventKind"
kind: "enum"
module: "D13"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D13.graphql#L44-L76"]
aliases: ["event kind"]
capabilities: ["get"]
cardDigest: "sha256:fb6520f8096a04975bf7fbba953257785a4fc37b7509aaad7c3179f0807be040"
---
# Enum EventKind

Kind of event (vocab-frontiers.yaml section 5). One enum replaces the pinned EventCategory + eventType pair; the family is a lookup, not a stored field.

Id `enum:EventKind` · module [D13](../modules/D13.md) · 28 values · used by 1 fields · raw SDL [sdl:EventKind](../sdl/EventKind.graphql)

## Values (28)

| value | description |
| --- | --- |
| `TRIAL_START` |  |
| `READOUT` |  |
| `DATA_PRESENTATION` |  |
| `RETRACTION` | A curated frontier milestone only (R-44): EVENT_ABOUT → D3 Publication; its clock cites the retraction notice's locator and no second date Assertion is written; the revision itself is D3 REVISES (or… |
| `REGULATORY_SUBMISSION` |  |
| `REGULATORY_ACCEPTANCE` |  |
| `REGULATORY_DESIGNATION` |  |
| `ADVISORY_COMMITTEE` |  |
| `APPROVAL` |  |
| `REJECTION` |  |
| `CLINICAL_HOLD` |  |
| `CLINICAL_HOLD_LIFTED` |  |
| `REGULATORY_STATUS_CHANGE` |  |
| `ENFORCEMENT_ACTION` |  |
| `POLICY_CHANGE` |  |
| `LAUNCH` |  |
| `RECALL` |  |
| `MARKET_WITHDRAWAL` |  |
| `SAFETY_SIGNAL` |  |
| `PROGRAM_DISCONTINUATION` |  |
| `FINANCING` |  |
| `ACQUISITION` |  |
| `PARTNERSHIP` |  |
| `AWARD` |  |
| `LEGAL_ACTION` |  |
| `MODEL_RELEASE` | Release of a D14 ModelVersion (EVENT_ABOUT the ModelVersion; biotech-schema-v2.3.0, R-BC1). |
| `DATA_RELEASE` | Release of a D14 DataAssetVersion (biotech-schema-v2.3.0, R-BC1). |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Event](../nodes/Event.md).`eventKind`
