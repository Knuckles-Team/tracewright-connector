"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

FAB_CHECK_CONTRACTS = (
    ToolUseContract(
        "tracewright-fab-check",
        (
            ToolStep(
                "tracewright_fab_check",
                params=("board_file", "fab_rules"),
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
FAB_CHECK_LINKS = (
    SurfaceLink(
        "tracewright-fab-check",
        tools=("tracewright_fab_check",),
        prompts=("tracewright-operator", "tracewright-steward"),
        skills=("tracewright-operations",),
    ),
)
