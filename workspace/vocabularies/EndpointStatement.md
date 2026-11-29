---
id: "enum:EndpointStatement"
kind: "enum"
module: "D13"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D13.graphql#L100-L105"]
aliases: ["endpoint statement"]
capabilities: ["get"]
cardDigest: "sha256:73c9a7dee65a26eec1c2a383ccb6781f353a073d63900ed5c52d7a80ee4ca473"
---
# Enum EndpointStatement

What the source STATES about the primary endpoint(s) of a READOUT. A capture of the sponsor's or investigator's statement, never BellLabs' judgment of the result (that is a D3 StudyResult or an Assessment).

Id `enum:EndpointStatement` · module [D13](../modules/D13.md) · 4 values · used by 1 fields · raw SDL [sdl:EndpointStatement](../sdl/EndpointStatement.graphql)

## Values (4)

| value | description |
| --- | --- |
| `MET` |  |
| `NOT_MET` |  |
| `MIXED` |  |
| `NOT_STATED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Event](../nodes/Event.md).`primaryEndpointStatement`
