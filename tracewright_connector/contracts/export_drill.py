"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

EXPORT_DRILL_CONTRACTS = (
    ToolUseContract(
        "tracewright-export-drill",
        (
            ToolStep(
                "tracewright_export_drill",
                params=("board",),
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
EXPORT_DRILL_LINKS = (
    SurfaceLink(
        "tracewright-export-drill",
        tools=("tracewright_export_drill",),
        prompts=("tracewright-operator", "tracewright-steward"),
        skills=("tracewright-operations",),
    ),
)
