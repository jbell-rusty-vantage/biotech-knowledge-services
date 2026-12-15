---
id: "enum:CaptureOutcome"
kind: "enum"
module: "D11"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D11.graphql#L28-L33"]
aliases: ["capture outcome"]
capabilities: ["get"]
cardDigest: "sha256:aa05f379cda9fbcd292351039792f8e9dd3e89fd9b698a5989aab4d4409b64d0"
---
# Enum CaptureOutcome

How one attempt ended. Both values mean the attempt left no complete capture; neither supports an absence statement.

Id `enum:CaptureOutcome` · module [D11](../modules/D11.md) · 2 values · used by 1 fields · raw SDL [sdl:CaptureOutcome](../sdl/CaptureOutcome.graphql)

## Values (2)

| value | description |
| --- | --- |
| `PARTIAL` | Bytes were received but not all of the requested content (truncated page, image-only PDF, lossy rendition). When the bytes are kept, snapshotUid names the kernel SourceSnapshot (captureCompleteness P… |
| `FAILED` | No usable content: transport, policy, quota or parser failure (failureKind says which). Usually no snapshot exists. |

Any value not listed here is not allowed in this release.

## Used by

- [CaptureAttempt](../nodes/CaptureAttempt.md).`outcome`
