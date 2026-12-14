"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

EXPORT_BOM_CONTRACTS = (
    ToolUseContract(
        "tracewright-export-bom",
        (
            ToolStep(
                "tracewright_export_bom",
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
EXPORT_BOM_LINKS = (
    SurfaceLink(
        "tracewright-export-bom",
        tools=("tracewright_export_bom",),
        prompts=("tracewright-operator", "tracewright-steward"),
        skills=("tracewright-operations",),
    ),
)
