---
id: "enum:AgentKind"
kind: "enum"
module: "K"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/kernel.graphql#L444-L451"]
aliases: ["agent kind"]
capabilities: ["get"]
cardDigest: "sha256:0bf3de94a468193e81a8f9ec197bf1f3410a163f2aea45c275e3b8cb2f9cf434"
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
