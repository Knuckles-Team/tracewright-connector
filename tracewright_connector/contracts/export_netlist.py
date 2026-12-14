"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

EXPORT_NETLIST_CONTRACTS = (
    ToolUseContract(
        "tracewright-export-netlist",
        (
            ToolStep(
                "tracewright_export_netlist",
                params=("schematic",),
                result=("exit_code", "stdout", "artifacts"),
                refusals=(
                    Refusal("INVALID_ARGUMENT", "an argument is empty"),
                    Refusal("CLI_NOT_FOUND", "the executable is not on PATH"),
                    Refusal("TIMEOUT", "the run exceeded its bound"),
                ),
            ),
        ),
    ),
)
EXPORT_NETLIST_LINKS = (
    SurfaceLink(
        "tracewright-export-netlist",
        tools=("tracewright_export_netlist",),
        prompts=("tracewright-operator", "tracewright-steward"),
        skills=("tracewright-operations",),
    ),
)
