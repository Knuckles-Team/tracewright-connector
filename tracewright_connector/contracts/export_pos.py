"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

EXPORT_POS_CONTRACTS = (
    ToolUseContract(
        "tracewright-export-pos",
        (
            ToolStep(
                "tracewright_export_pos",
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
EXPORT_POS_LINKS = (
    SurfaceLink(
        "tracewright-export-pos",
        tools=("tracewright_export_pos",),
        prompts=("tracewright-operator", "tracewright-steward"),
        skills=("tracewright-operations",),
    ),
)
