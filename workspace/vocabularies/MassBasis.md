---
id: "enum:MassBasis"
kind: "enum"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D1.graphql#L230-L236"]
aliases: ["mass basis"]
capabilities: ["get"]
cardDigest: "sha256:9079d2621897c642384a3cf2f59dbfff7b5239232069b9f3ab6c6051b4d10cc6"
---
# Enum MassBasis

Mass basis of a stated mass — the one shared vocabulary (owner D1; consumed by D3 InterventionComponent.massBasis and D6 ComponentLineProperties.massBasis, adversarial-review stage): the listed salt/ester/hydrate form as named, its active moiety, a nutrient equivalent (e.g. 'as pyridoxine'), the material as is, or not stated. Conversions between bases are CALCULATED Assertions, never a re-declaration. No D1 field uses it since the review (content mass basis is a qualifier).

Id `enum:MassBasis` · module [D1](../modules/D1.md) · 5 values · used by 2 fields · raw SDL [sdl:MassBasis](../sdl/MassBasis.graphql)

## Values (5)

| value | description |
| --- | --- |
| `SALT_FORM` |  |
| `ACTIVE_MOIETY` |  |
| `NUTRIENT_EQUIVALENT` |  |
| `MATERIAL_AS_IS` |  |
| `UNSPECIFIED` |  |

Any value not listed here is not allowed in this release.

## Used by

- [InterventionComponent](../nodes/InterventionComponent.md).`massBasis`
- `ComponentLineProperties`.`massBasis`
