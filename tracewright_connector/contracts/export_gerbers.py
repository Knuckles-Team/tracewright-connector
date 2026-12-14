"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

EXPORT_GERBERS_CONTRACTS = (
    ToolUseContract(
        "tracewright-export-gerbers",
        (
            ToolStep(
                "tracewright_export_gerbers",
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
EXPORT_GERBERS_LINKS = (
    SurfaceLink(
        "tracewright-export-gerbers",
        tools=("tracewright_export_gerbers",),
        prompts=("tracewright-operator", "tracewright-steward"),
        skills=("tracewright-operations",),
    ),
)
