---
id: "enum:QuantityComparator"
kind: "enum"
module: "D1"
schemaReleaseDigest: "sha256:126973f3f89d765e9acd125d978cd9d69fe5328fe8b957af60866fcab6d330e3"
sourceRefs: ["release:sdl/modules/D1.graphql#L199-L212"]
aliases: ["quantity comparator"]
capabilities: ["get"]
cardDigest: "sha256:7978e4b9a7ae0c036ec1b46f2a9853d461e35d8afc1f6f0dd268ad7695dedd87"
---
# Enum QuantityComparator

Comparator of a stated quantity — the one comparator enum of the schema (owner D1, R-57). Consumers: D1 ContentEdgeProperties.comparator; D5 ProtocolStep.thresholdComparator and UseConstraint.doseComparator (D5 threshold enum retired); D8 specification fields (D8 spec enum retired: NOT_LESS_THAN -> GTE, NOT_MORE_THAN -> LTE, RANGE -> BETWEEN, EQUALS -> EQ, ABSENT_IN -> ABSENT; mapping in the release migration/v1-map.yaml enums.valueMappings); D12. BETWEEN keeps quantity null and the bounds in the Assertion qualifier range:<low>-<high>. OUTSIDE_REFERENCE_RANGE (D5 thresholds), ABSENT, CONFORMS_TO_DESCRIPTION, REFERENCE_ONLY and UNKNOWN (D8 specifications) carry no point value.

Id `enum:QuantityComparator` · module [D1](../modules/D1.md) · 12 values · used by 4 fields · raw SDL [sdl:QuantityComparator](../sdl/QuantityComparator.graphql)

## Values (12)

| value | description |
| --- | --- |
| `EQ` |  |
| `APPROX` |  |
| `GTE` |  |
| `GT` |  |
| `LTE` |  |
| `LT` |  |
| `BETWEEN` |  |
| `OUTSIDE_REFERENCE_RANGE` |  |
| `ABSENT` |  |
| `CONFORMS_TO_DESCRIPTION` |  |
| `REFERENCE_ONLY` |  |
| `UNKNOWN` |  |

Any value not listed here is not allowed in this release.

## Used by

- `ContentEdgeProperties`.`comparator`
- [ProtocolStep](../nodes/ProtocolStep.md).`thresholdComparator`
- [UseConstraint](../nodes/UseConstraint.md).`doseComparator`
- [QualityResult](../nodes/QualityResult.md).`specComparator`
