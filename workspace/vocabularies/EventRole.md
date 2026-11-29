---
id: "enum:EventRole"
kind: "enum"
module: "D13"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D13.graphql#L115-L149"]
aliases: ["event role"]
capabilities: ["get"]
cardDigest: "sha256:7bc7bd61b08884e53207cf90feca6475db54dfce9d43a63cf205a779a1110965"
---
# Enum EventRole

Role of an organization or person in an event (INVOLVES). Merges the pinned HOSTS_EVENT, SPEAKS_AT, EXHIBITS_AT and EventRoleEdgeProperties.participantRole strings. What the source printed ('lead investor', 'sole book-running manager') is the authorizing Assertion's qualifier roleText:<label>, never an edge field (kernel rule M11(3)).

Id `enum:EventRole` · module [D13](../modules/D13.md) · 19 values · used by 1 fields · raw SDL [sdl:EventRole](../sdl/EventRole.graphql)

## Values (19)

| value | description |
| --- | --- |
| `SPONSOR` | Runs the trial or program the event is about. |
| `APPLICANT` | Files or holds the application (NDA/BLA/MAA holder). Written only while no D8 RegulatoryRecord documents the event (a submission, a hold); once DOCUMENTED_BY_RECORD exists the applicant is the record… |
| `REGULATOR` | Regulator or agency that acts (holds, rejects, designates, enforces). Written only while no D8 RegulatoryRecord documents the event (a clinical hold or a designation known only from the sponsor); onc… |
| `ISSUER` | Issuer of the securities sold in a FINANCING (registered direct, ATM sales, IPO, follow-on). Written only while no DOCUMENTED_BY_RECORD exists; with one, the issuer is the record's ISSUED_BY (executo… |
| `BORROWER` | Borrower under a loan or credit facility in a FINANCING (adversarial review: the financed party of a loan tranche issues no securities). |
| `INVESTOR` |  |
| `LEAD_INVESTOR` |  |
| `LENDER` |  |
| `UNDERWRITER` | Underwriter, placement agent or at-the-market sales agent; the printed title is the authorizing Assertion's qualifier roleText. |
| `ACQUIRER` |  |
| `ACQUIREE` |  |
| `PARTNER` | Counterparty in a license, collaboration or option deal. |
| `PRESENTER` | Presents data or a paper (conference speaker, presenting author). |
| `LICENSOR` | Grants rights in a license deal (biotech-schema-v2.3.0, R-BC1). |
| `LICENSEE` | Receives rights in a license deal (biotech-schema-v2.3.0, R-BC1). |
| `COMPUTE_PROVIDER` | Supplies compute in a partnership (biotech-schema-v2.3.0, R-BC1); never implied by INVESTOR. |
| `DATA_CONTRIBUTOR` | Contributes data, including federated contributions (biotech-schema-v2.3.0, R-BC1). |
| `MODEL_PROVIDER` | Provides a model or model access in a partnership (biotech-schema-v2.3.0, R-BC1). |
| `OTHER` | Other party; the authorizing Assertion's qualifier roleText says what the source printed. Funder and recipient of an AWARD are not event roles: they are D7 Award AWARDED_BY / AWARDED_TO. |

Any value not listed here is not allowed in this release.

## Used by

- `EventRoleEdgeProperties`.`role`
