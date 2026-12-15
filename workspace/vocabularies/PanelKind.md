---
id: "enum:PanelKind"
kind: "enum"
module: "D6"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D6.graphql#L136-L145"]
aliases: ["panel kind"]
capabilities: ["get"]
cardDigest: "sha256:84f1e20af42984ffa1e87500344798736f2c362281d00dcefb74451274b78deb"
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
