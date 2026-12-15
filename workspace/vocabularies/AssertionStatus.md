---
id: "enum:AssertionStatus"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L204-L212"]
aliases: ["assertion status"]
capabilities: ["get"]
cardDigest: "sha256:cccdaf949e29b5027c8c0bfec0a5268f3f980fed1bbed5531629e6ec629b9793"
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
