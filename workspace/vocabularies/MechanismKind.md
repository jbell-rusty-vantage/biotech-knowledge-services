---
id: "enum:MechanismKind"
kind: "enum"
module: "D2"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D2.graphql#L40-L49"]
aliases: ["mechanism kind"]
capabilities: ["get"]
cardDigest: "sha256:32dc20b11b8a20639436ee1b6ff328597df501461930f5cae780e254e3f0e582"
---
# Enum MechanismKind

What kind of mechanism concept a Mechanism node is. Hallmarks and curated pathway records are kinds, not types.

Id `enum:MechanismKind` · module [D2](../modules/D2.md) · 4 values · used by 1 fields · raw SDL [sdl:MechanismKind](../sdl/MechanismKind.graphql)

## Values (4)

| value | description |
| --- | --- |
| `HALLMARK` | One of the twelve hallmarks of aging (Lopez-Otin 2023), BellLabs-curated. |
| `PROCESS` | A biological process (GO biological process scope, e.g. cellular senescence, macroautophagy). |
| `PATHWAY` | A curated pathway record (Reactome, WikiPathways, KEGG) with its own participant list. |
| `MOLECULAR_FUNCTION` | A molecular function or activity (e.g. sirtuin protein deacylation, complex I NADH dehydrogenase activity). |

Any value not listed here is not allowed in this release.

## Used by

- [Mechanism](../nodes/Mechanism.md).`mechanismKind`
