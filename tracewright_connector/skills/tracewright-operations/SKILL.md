---
name: tracewright-operations
skill_type: skill
domain: connector
description: Operate Tracewright through its MCP tools. Use when reading or changing Tracewright records.
---

# Tracewright operations

Read before you change. Ask for approval before any write; delete only after the user confirms.

## Vectors
- `tracewright_run_erc`: Run the KiCad electrical rules check on a schematic.
- `tracewright_run_drc`: Run the KiCad design rules check on a board.
- `tracewright_export_netlist`: Export the schematic netlist.
- `tracewright_export_bom`: Export the bill of materials from the schematic.
- `tracewright_export_gerbers`: Export the Gerber set from a board.
- `tracewright_export_drill`: Export the drill files from a board.
- `tracewright_export_pos`: Export the pick-and-place file from a board.
- `tracewright_export_step`: Export the 3D STEP model of a board.
- `tracewright_export_glb`: Export the glTF binary model of a board.
- `tracewright_fab_check`: Check a board against a fabricator capability profile: run the KiCad design rules check with the fabricator's published minimum track width, clearance and drill.
