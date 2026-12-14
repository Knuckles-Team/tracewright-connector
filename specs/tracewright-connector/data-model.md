# CONN-TRACEWRIGHT-CONNECTOR — Data model

The records below are the types this connector adds. The row that defines each type is `CONN-TRACEWRIGHT-CONNECTOR-R001`; the classes and join properties are declared in the ontology block of `tracewright_connector/ontology/tracewright.ttl`.

## Record classes

- `KiCadErcReport` (Ki Cad Erc Report) rolls up onto `core:Assessment`, `core:Concept`.
  - Source `tracewright_run_erc` read by `tracewright_run_erc`.
- `KiCadDrcReport` (Ki Cad Drc Report) rolls up onto `core:Assessment`, `core:Concept`.
  - Source `tracewright_run_drc` read by `tracewright_run_drc`.
- `KiCadNetlist` (Ki Cad Netlist) rolls up onto `core:Document`, `core:Concept`.
  - Source `tracewright_export_netlist` read by `tracewright_export_netlist`.
- `KiCadBom` (Ki Cad Bom) rolls up onto `core:Document`, `core:Concept`.
  - Source `tracewright_export_bom` read by `tracewright_export_bom`.
- `KiCadGerberSet` (Ki Cad Gerber Set) rolls up onto `core:Artifact`, `core:Concept`.
  - Source `tracewright_export_gerbers` read by `tracewright_export_gerbers`.
- `KiCadDrillSet` (Ki Cad Drill Set) rolls up onto `core:Artifact`, `core:Concept`.
  - Source `tracewright_export_drill` read by `tracewright_export_drill`.
- `KiCadPlacementFile` (Ki Cad Placement File) rolls up onto `core:Document`, `core:Concept`.
  - Source `tracewright_export_pos` read by `tracewright_export_pos`.
- `KiCadStepModel` (Ki Cad Step Model) rolls up onto `core:Artifact`, `core:Concept`.
  - Source `tracewright_export_step` read by `tracewright_export_step`.
- `KiCadGlbModel` (Ki Cad Glb Model) rolls up onto `core:Artifact`, `core:Concept`.
  - Source `tracewright_export_glb` read by `tracewright_export_glb`.
- `FabricationCheck` (Fabrication Check) rolls up onto `core:Assessment`, `core:Concept`.
  - Source `tracewright_fab_check` read by `tracewright_fab_check`.

## Ontology

Join properties the ontology declares:

- `lineComponent` joins `KiCadBom` onto the core class `SupplyChainItem`.
- `boardArtifact` joins `KiCadStepModel` onto the core class `Artifact`.
- `designIdentity` joins `KiCadNetlist` onto the core class `IdentityGroup`.
- `placementIdentity` joins `KiCadPlacementFile` onto the core class `IdentityGroup`.
- `ercFindings` joins `KiCadErcReport` onto the core class `Assessment`.
- `drcFindings` joins `KiCadDrcReport` onto the core class `Assessment`.
- `fabricationPackage` joins `KiCadGerberSet` onto the core class `Artifact`.
- `drillPackage` joins `KiCadDrillSet` onto the core class `Artifact`.
- `viewableModel` joins `KiCadGlbModel` onto the core class `Artifact`.
- `fabricationAssessment` joins `FabricationCheck` onto the core class `Assessment`.
