---
id: "enum:PanelKind"
kind: "enum"
module: "D6"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D6.graphql#L136-L145"]
aliases: ["panel kind"]
capabilities: ["get"]
cardDigest: "sha256:f9854ccc364367e7166444883a3e6b771acfbe9f4695e9325813f0b1c22f24b5"
---
# Enum PanelKind

Which regulated or declared panel the label version is.

Id `enum:PanelKind` · module [D6](../modules/D6.md) · 7 values · used by 1 fields · raw SDL [sdl:PanelKind](../sdl/PanelKind.graphql)

## Values (7)

| value | description |
| --- | --- |
| `SUPPLEMENT_FACTS` |  |
| `NUTRITION_FACTS` |  |
| `DRUG_FACTS` |  |
| `PRESCRIBING_INFORMATION` | Prescribing information (SPL / package insert) of a prescription drug (R-88). |
| `MENU_DECLARATION` |  |
| `INGREDIENT_STATEMENT` |  |
| `OTHER` |  |

Any value not listed here is not allowed in this release.

## Used by

- [LabelVersion](../nodes/LabelVersion.md).`panelKind`
