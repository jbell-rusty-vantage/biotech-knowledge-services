---
id: "enum:MolecularEntityKind"
kind: "enum"
module: "D2"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D2.graphql#L71-L79"]
aliases: ["molecular entity kind"]
capabilities: ["get"]
cardDigest: "sha256:1335b4e264c396eed52fc962a68192aabb48171417f350e568b9ae73aa87b4a5"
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
