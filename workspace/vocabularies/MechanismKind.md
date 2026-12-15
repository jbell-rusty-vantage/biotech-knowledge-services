---
id: "enum:MechanismKind"
kind: "enum"
module: "D2"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D2.graphql#L40-L49"]
aliases: ["mechanism kind"]
capabilities: ["get"]
cardDigest: "sha256:a0c568dd5b0b180073e25702ee1e3eba22410116116dad8fad61537ebd270779"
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
