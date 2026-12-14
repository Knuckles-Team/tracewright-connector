"""The contracts package: the served tuples, assembled one resource at a time."""

from scion_sdk.surface_contracts import BusinessRole

from ._locations import LOCATIONS as LOCATIONS
from .export_bom import EXPORT_BOM_CONTRACTS, EXPORT_BOM_LINKS
from .export_drill import EXPORT_DRILL_CONTRACTS, EXPORT_DRILL_LINKS
from .export_gerbers import EXPORT_GERBERS_CONTRACTS, EXPORT_GERBERS_LINKS
from .export_glb import EXPORT_GLB_CONTRACTS, EXPORT_GLB_LINKS
from .export_netlist import EXPORT_NETLIST_CONTRACTS, EXPORT_NETLIST_LINKS
from .export_pos import EXPORT_POS_CONTRACTS, EXPORT_POS_LINKS
from .export_step import EXPORT_STEP_CONTRACTS, EXPORT_STEP_LINKS
from .fab_check import FAB_CHECK_CONTRACTS, FAB_CHECK_LINKS
from .run_drc import RUN_DRC_CONTRACTS, RUN_DRC_LINKS
from .run_erc import RUN_ERC_CONTRACTS, RUN_ERC_LINKS

CONTRACTS = (
    *RUN_ERC_CONTRACTS,
    *RUN_DRC_CONTRACTS,
    *EXPORT_NETLIST_CONTRACTS,
    *EXPORT_BOM_CONTRACTS,
    *EXPORT_GERBERS_CONTRACTS,
    *EXPORT_DRILL_CONTRACTS,
    *EXPORT_POS_CONTRACTS,
    *EXPORT_STEP_CONTRACTS,
    *EXPORT_GLB_CONTRACTS,
    *FAB_CHECK_CONTRACTS,
)
LINKS = (
    *RUN_ERC_LINKS,
    *RUN_DRC_LINKS,
    *EXPORT_NETLIST_LINKS,
    *EXPORT_BOM_LINKS,
    *EXPORT_GERBERS_LINKS,
    *EXPORT_DRILL_LINKS,
    *EXPORT_POS_LINKS,
    *EXPORT_STEP_LINKS,
    *EXPORT_GLB_LINKS,
    *FAB_CHECK_LINKS,
)
ROLES = (
    BusinessRole(
        "steward",
        tasks=(
            "tracewright-run-erc",
            "tracewright-run-drc",
            "tracewright-export-netlist",
            "tracewright-export-bom",
            "tracewright-export-gerbers",
            "tracewright-export-drill",
            "tracewright-export-pos",
            "tracewright-export-step",
            "tracewright-export-glb",
            "tracewright-fab-check",
        ),
    ),
)
