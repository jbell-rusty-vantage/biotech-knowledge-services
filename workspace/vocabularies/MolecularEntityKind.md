---
id: "enum:MolecularEntityKind"
kind: "enum"
module: "D2"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D2.graphql#L71-L79"]
aliases: ["molecular entity kind"]
capabilities: ["get"]
cardDigest: "sha256:2d43ef6bc8f1cada885d00ea66a9e97cb1ab17fdc31eee456a4687993c771a5c"
---
# Enum MolecularEntityKind

Kind of molecular entity. Endogenous small molecules (NAD+, NAAD) are not here: they are D1 ChemicalSubstances.

Id `enum:MolecularEntityKind` · module [D2](../modules/D2.md) · 6 values · used by 1 fields · raw SDL [sdl:MolecularEntityKind](../sdl/MolecularEntityKind.graphql)

## Values (6)

| value | description |
| --- | --- |
| `GENE` |  |
| `PROTEIN` |  |
| `PROTEIN_COMPLEX` |  |
| `PROTEIN_FAMILY` |  |
| `NCRNA` |  |
| `DESIGNED_PROTEIN` | A computationally designed protein with no UniProt accession (identity by SEQUENCE_DIGEST, ID-22; biotech-schema-v2.3.0, R-BC1). |

Any value not listed here is not allowed in this release.

## Used by

- [MolecularEntity](../nodes/MolecularEntity.md).`entityKind`
