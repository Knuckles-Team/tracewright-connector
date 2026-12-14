# CONN-TRACEWRIGHT-CONNECTOR — Tracewright connector

Owner: tracewright-connector.

## Outcome

The Tracewright connector serves one MCP tool per brief vector and states the fleet joins.

## Scope

In scope: the vectors, prompts, skills, ontology and fleet joins of Tracewright.
Out of scope: server start, tests of SDK behavior, version files, container files and gates (the SDK and pipelines own them).

## Why a new spec

No spec in this repository owns the Tracewright operations.

## User Scenarios & Testing

### User Story 1 - Call a tool (Priority: P1)

An operator calls a served Tracewright tool.

**Acceptance Scenarios**:

1. **Given** a valid call, **When** the tool runs, **Then** the run is bounded by the timeout setting, sandboxed, and returns its exit code, stdout and artifacts.

### User Story 2 - Every refusal is declared and produced (Priority: P1)

A caller makes the call the row refuses: when a caller invokes a vector tool with an empty argument, the executable is missing or the run exceeds its bound.

**Acceptance Scenarios**:

1. **Given** that call, **When** the tool runs, **Then** The call refuses with the typed code the contracts declare, before any run or as the run is killed.

### Edge Cases

- A provider error reaches the caller as the SDK error, never as a swallowed result.

## Assumptions

- The Tracewright executable stays on PATH; every run stays bounded by the timeout setting.
- The SDK keeps owning the run bound, the sandbox and the typed refusal path.
- The vectors are the brief's real ones; extending them extends the rows in the same change.

## Cross-connector use cases

The Tracewright record classes join with the classes other fleet connectors serve
through the identities below. Each competency question joins this connector's classes
with the classes served by at least two other fleet connectors.

### CQ-1 Do the BOM lines of this KiCad schematic exist in partsbin with stock and lifecycle, and does the board target match the firmwright firmware?

- Join keys: BOM part numbers to Digi-Key and Mouser part numbers; board name to firmware board
- OWL: KiCadBom lineComponent core:Device; KiCadStepModel boardArtifact core:Artifact
- SHACL: every BOM line resolves to a catalogue component; every board export names an artifact
- UQL: SELECT ?b ?d WHERE { ?b a tw:KiCadBom ; tw:lineComponent ?d }

The join properties the ontology declares for this question:

- `:lineComponent` joins `:KiCadBom` onto the declared core class `core:SupplyChainItem`.
- `:boardArtifact` joins `:KiCadStepModel` onto the declared core class `core:Artifact`.

### CQ-2 Which design identities does this netlist and placement share with concordance and the parts it names?

- Join keys: reference designators and part identities to concordance QIDs
- OWL: KiCadNetlist designIdentity core:IdentityGroup; KiCadPlacementFile placementIdentity core:IdentityGroup
- SHACL: every netlist names the identities of its parts
- UQL: SELECT ?n ?id WHERE { ?n a tw:KiCadNetlist ; tw:designIdentity ?id }

The join properties the ontology declares for this question:

- `:designIdentity` joins `:KiCadNetlist` onto the declared core class `core:IdentityGroup`.
- `:placementIdentity` joins `:KiCadPlacementFile` onto the declared core class `core:IdentityGroup`.

### CQ-3 Which design rule and ERC findings does the tracewright board carry into the firmwright firmware review and the partsbin lifecycle check?

- Join keys: ERC and DRC finding ids to firmware review items and part lifecycle states
- OWL: KiCadErcReport ercFindings core:Assessment; KiCadDrcReport drcFindings core:Assessment; KiCadGerberSet fabricationPackage core:Artifact; KiCadDrillSet drillPackage core:Artifact; KiCadGlbModel viewableModel core:Artifact; FabricationCheck fabricationAssessment core:Assessment
- SHACL: every rule check report is filed as an assessment; every export package is an artifact; every fabrication check is filed as an assessment
- UQL: SELECT ?e ?a WHERE { ?e a tw:KiCadErcReport ; tw:ercFindings ?a }

The join properties the ontology declares for this question:

- `:ercFindings` joins `:KiCadErcReport` onto the declared core class `core:Assessment`.
- `:drcFindings` joins `:KiCadDrcReport` onto the declared core class `core:Assessment`.
- `:fabricationPackage` joins `:KiCadGerberSet` onto the declared core class `core:Artifact`.
- `:drillPackage` joins `:KiCadDrillSet` onto the declared core class `core:Artifact`.
- `:viewableModel` joins `:KiCadGlbModel` onto the declared core class `core:Artifact`.
- `:fabricationAssessment` joins `:FabricationCheck` onto the declared core class `core:Assessment`.
