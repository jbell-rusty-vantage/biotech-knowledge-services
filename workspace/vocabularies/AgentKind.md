---
id: "enum:AgentKind"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/kernel.graphql#L444-L451"]
aliases: ["agent kind"]
capabilities: ["get"]
cardDigest: "sha256:081dd4db39e53aff6e208da37cbda591ace49567c913401c310a0ee8f95ee675"
---
# Enum AgentKind

Kind of agent (Biolink AgentTypeEnum).

Id `enum:AgentKind` · module [K](../modules/K.md) · 6 values · used by 1 fields · raw SDL [sdl:AgentKind](../sdl/AgentKind.graphql)

## Values (6)

| value | description |
| --- | --- |
| `MANUAL_AGENT` |  |
| `AUTOMATED_AGENT` |  |
| `TEXT_MINING_AGENT` |  |
| `DATA_ANALYSIS_PIPELINE` |  |
| `COMPUTATIONAL_MODEL` |  |
| `MANUAL_VALIDATION_OF_AUTOMATED_AGENT` |  |

Any value not listed here is not allowed in this release.

## Used by

- [Agent](../nodes/Agent.md).`agentKind`
