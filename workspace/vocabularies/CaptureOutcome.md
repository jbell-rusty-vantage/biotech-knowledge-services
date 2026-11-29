---
id: "enum:CaptureOutcome"
kind: "enum"
module: "D11"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D11.graphql#L28-L33"]
aliases: ["capture outcome"]
capabilities: ["get"]
cardDigest: "sha256:483010fad4d55353cd7ecc8f17916a168be64aa8ce05d795412b9e6526584676"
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
