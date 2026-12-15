---
id: "enum:EndpointStatement"
kind: "enum"
module: "D13"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D13.graphql#L100-L105"]
aliases: ["endpoint statement"]
capabilities: ["get"]
cardDigest: "sha256:136c6647965fcadb89c632895f09c28cef0248224d52cf2aa591ca53ab878373"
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
