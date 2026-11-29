---
id: "enum:AssertionStatus"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L204-L212"]
aliases: ["assertion status"]
capabilities: ["get"]
cardDigest: "sha256:806b0def699c4f28a30a0ff27fd26df6944f70debe6a435d509c98b3b106dd85"
---
# Enum AssertionStatus

Capture-fidelity status of an Assertion (is it an accurate record of what the asserter said at the span); never truth. Projection of CAPTURE_FIDELITY adjudications (see 09-reasoning.md, verdict mapping).

Id `enum:AssertionStatus` · module [K](../modules/K.md) · 7 values · used by 1 fields · raw SDL [sdl:AssertionStatus](../sdl/AssertionStatus.graphql)

## Values (7)

| value | description |
| --- | --- |
| `EXTRACTED` |  |
| `PROPOSED` |  |
| `ACCEPTED` |  |
| `REJECTED` |  |
| `DISPUTED` |  |
| `SUPERSEDED` |  |
| `UNRESOLVED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Assertion](../nodes/Assertion.md).`status`
