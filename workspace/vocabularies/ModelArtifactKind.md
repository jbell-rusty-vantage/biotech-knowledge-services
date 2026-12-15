---
id: "enum:ModelArtifactKind"
kind: "enum"
module: "D14"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D14.graphql#L234-L245"]
aliases: ["model artifact kind"]
capabilities: ["get"]
cardDigest: "sha256:3c683b9645b27219141701fd42f36cf921ef24c443fe679c40841c8ad0be1816"
---
# Enum ModelArtifactKind

What kind of artifact a ModelVersion is.

Id `enum:ModelArtifactKind` · module [D14](../modules/D14.md) · 5 values · used by 1 fields · raw SDL [sdl:ModelArtifactKind](../sdl/ModelArtifactKind.graphql)

## Values (5)

| value | description |
| --- | --- |
| `WEIGHTS_RELEASE` | Downloadable or gated weights with a fixed checkpoint. |
| `HOSTED_SERVICE` | A hosted server, web tool or API whose model may change behind a stable URL (pinned by observation date). |
| `AGENT_SYSTEM` | An agent system that calls one or more base models and tools (BUILT_ON_MODEL). |
| `PIPELINE` | A multi-model pipeline published as one artifact. |
| `INTERNAL_ONLY` | A model known only from its owner's statements (internal platform). |

Any value not listed here is not allowed in this release.

## Used by

- [ModelVersion](../nodes/ModelVersion.md).`artifactKind`
