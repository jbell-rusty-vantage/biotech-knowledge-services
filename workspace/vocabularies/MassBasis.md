---
id: "enum:MassBasis"
kind: "enum"
module: "D1"
schemaReleaseDigest: "sha256:c8e243f2d0345510db7cacc20b938923d6125d02f2956d10e4513accea04bff1"
sourceRefs: ["release:sdl/modules/D1.graphql#L230-L236"]
aliases: ["mass basis"]
capabilities: ["get"]
cardDigest: "sha256:99703a1ea058f3b7defb6bdece0bb8687091d4816b002e4390329ec91721211d"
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
