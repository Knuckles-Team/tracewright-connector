# tracewright-connector

![PyPI - Version](https://img.shields.io/pypi/v/tracewright-connector)
![PyPI - License](https://img.shields.io/pypi/l/tracewright-connector)
![GitHub last commit](https://img.shields.io/github/last-commit/Knuckles-Team/tracewright-connector)

> MCP connector for Tracewright.

## Overview

The connector serves the Tracewright CLI vectors over MCP: every run is bounded, sandboxed and collects its artifacts. The SDK serves everything over MCP: tools, prompts, skills, ontology resources and the data-source declaration (`connector://resources`).

## Tools

The SDK serves one tool per vector, named `tracewright_<vector>`.

| Tool | What it does |
|---|---|
| `tracewright_run_erc` | Run the KiCad electrical rules check on a schematic |
| `tracewright_run_drc` | Run the KiCad design rules check on a board |
| `tracewright_export_netlist` | Export the schematic netlist |
| `tracewright_export_bom` | Export the bill of materials from the schematic |
| `tracewright_export_gerbers` | Export the Gerber set from a board |
| `tracewright_export_drill` | Export the drill files from a board |
| `tracewright_export_pos` | Export the pick-and-place file from a board |
| `tracewright_export_step` | Export the 3D STEP model of a board |
| `tracewright_export_glb` | Export the glTF binary model of a board |
| `tracewright_fab_check` | Check a board against a fabricator capability profile: run the KiCad design rules check with the fabricator's published minimum track width, clearance and drill |

## Data sources

Declared in `tracewright_connector/connector_sources.py` and served as `connector://resources`.

| Source | Tool | Record type |
|---|---|---|
| `tracewright_run_erc` | `tracewright_run_erc` | `KiCadErcReport` |
| `tracewright_run_drc` | `tracewright_run_drc` | `KiCadDrcReport` |
| `tracewright_export_netlist` | `tracewright_export_netlist` | `KiCadNetlist` |
| `tracewright_export_bom` | `tracewright_export_bom` | `KiCadBom` |
| `tracewright_export_gerbers` | `tracewright_export_gerbers` | `KiCadGerberSet` |
| `tracewright_export_drill` | `tracewright_export_drill` | `KiCadDrillSet` |
| `tracewright_export_pos` | `tracewright_export_pos` | `KiCadPlacementFile` |
| `tracewright_export_step` | `tracewright_export_step` | `KiCadStepModel` |
| `tracewright_export_glb` | `tracewright_export_glb` | `KiCadGlbModel` |
| `tracewright_fab_check` | `tracewright_fab_check` | `FabricationCheck` |

## Installation

```bash
pip install tracewright-connector
tracewright-connector --transport stdio
```

For HTTP, `tracewright-connector --transport streamable-http --host 0.0.0.0 --port 8000`. The connector is also published as a container image by the shared release pipeline.

## Configuration

| Variable | Kind | Meaning |
|---|---|---|
| `TRACEWRIGHT_COMMAND` | Executable | The CLI command the run executes; unset uses the brief's default. |
| `TRACEWRIGHT_TIMEOUT` | Seconds | The bound of one run; expired runs are killed with a typed refusal. |

Transport, auth, TLS profile, retries and credential rotation are SDK components; see the scion-sdk documentation for the inherited `SCION_*` and `MCP_*` variables.

## Specifications

Every behavior is a row in `specs/tracewright-connector/` with a bound test (`specs/README.md` indexes the specs). Status is computed, never written. `specs/tracewright-connector/research.md` ends with a `Reviewer:` line that reads `pending` until a different agent has run the `spec-red-team` skill.

## Development

```bash
uv sync --all-extras
uv run pytest
uvx pre-commit run --all-files
```

`AGENTS.md` holds the contributor guidance, the spec-driven flow and the release steps (bump first, tag last).

## License

MIT. See `LICENSE`.
