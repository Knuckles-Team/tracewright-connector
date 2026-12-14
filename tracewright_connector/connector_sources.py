"""Declared data sources: typed data the SDK reads with `load_declaration`."""

from scion_sdk.ingest.live_declaration import source_meta

SCHEMA_VERSION = 1

SOURCES = (
    source_meta(
        tool="tracewright_run_erc",
        source_id="tracewright_run_erc",
        record_type="KiCadErcReport",
        id_field="id",
        ontology_class="KiCadErcReport",
        fields={"id": "id"},
    ),
    source_meta(
        tool="tracewright_run_drc",
        source_id="tracewright_run_drc",
        record_type="KiCadDrcReport",
        id_field="id",
        ontology_class="KiCadDrcReport",
        fields={"id": "id"},
    ),
    source_meta(
        tool="tracewright_export_netlist",
        source_id="tracewright_export_netlist",
        record_type="KiCadNetlist",
        id_field="id",
        ontology_class="KiCadNetlist",
        fields={"id": "id"},
    ),
    source_meta(
        tool="tracewright_export_bom",
        source_id="tracewright_export_bom",
        record_type="KiCadBom",
        id_field="id",
        ontology_class="KiCadBom",
        fields={"id": "id"},
    ),
    source_meta(
        tool="tracewright_export_gerbers",
        source_id="tracewright_export_gerbers",
        record_type="KiCadGerberSet",
        id_field="id",
        ontology_class="KiCadGerberSet",
        fields={"id": "id"},
    ),
    source_meta(
        tool="tracewright_export_drill",
        source_id="tracewright_export_drill",
        record_type="KiCadDrillSet",
        id_field="id",
        ontology_class="KiCadDrillSet",
        fields={"id": "id"},
    ),
    source_meta(
        tool="tracewright_export_pos",
        source_id="tracewright_export_pos",
        record_type="KiCadPlacementFile",
        id_field="id",
        ontology_class="KiCadPlacementFile",
        fields={"id": "id"},
    ),
    source_meta(
        tool="tracewright_export_step",
        source_id="tracewright_export_step",
        record_type="KiCadStepModel",
        id_field="id",
        ontology_class="KiCadStepModel",
        fields={"id": "id"},
    ),
    source_meta(
        tool="tracewright_export_glb",
        source_id="tracewright_export_glb",
        record_type="KiCadGlbModel",
        id_field="id",
        ontology_class="KiCadGlbModel",
        fields={"id": "id"},
    ),
    source_meta(
        tool="tracewright_fab_check",
        source_id="tracewright_fab_check",
        record_type="FabricationCheck",
        id_field="id",
        ontology_class="FabricationCheck",
        fields={"id": "id"},
    ),
)
