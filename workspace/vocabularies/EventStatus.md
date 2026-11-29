---
id: "enum:EventStatus"
kind: "enum"
module: "D13"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D13.graphql#L79-L88"]
aliases: ["event status"]
capabilities: ["get"]
cardDigest: "sha256:02d03917c1beb3d7aa06336156f3c08f7ed72f0fc38eb4df6247919db2c07e64"
---
# Enum EventStatus

Materialized lifecycle of an Event from its time Assertions (never truth, never a judgment). A slip or a missed date is computed (Q-D13-11), not a status.

Id `enum:EventStatus` · module [D13](../modules/D13.md) · 4 values · used by 1 fields · raw SDL [sdl:EventStatus](../sdl/EventStatus.graphql)

## Values (4)

| value | description |
| --- | --- |
| `PLANNED` | Only EVENT_SCHEDULED assertions exist (a guided readout, a PDUFA goal date, an expected launch). |
| `IN_PROGRESS` | A durative event has started (EVENT_OCCURRED with validFrom, no validTo yet). |
| `OCCURRED` | An accepted EVENT_OCCURRED assertion exists. |
| `CANCELLED` | An accepted EVENT_CANCELLED assertion exists (the sponsor or regulator called it off). |

Any value not listed here is not allowed in this release.

## Used by

- [Event](../nodes/Event.md).`eventStatus`
