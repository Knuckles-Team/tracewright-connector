"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

EXPORT_STEP_CONTRACTS = (
    ToolUseContract(
        "tracewright-export-step",
        (
            ToolStep(
                "tracewright_export_step",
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
EXPORT_STEP_LINKS = (
    SurfaceLink(
        "tracewright-export-step",
        tools=("tracewright_export_step",),
        prompts=("tracewright-operator", "tracewright-steward"),
        skills=("tracewright-operations",),
    ),
)
