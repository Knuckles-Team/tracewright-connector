"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

RUN_DRC_CONTRACTS = (
    ToolUseContract(
        "tracewright-run-drc",
        (
            ToolStep(
                "tracewright_run_drc",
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
RUN_DRC_LINKS = (
    SurfaceLink(
        "tracewright-run-drc",
        tools=("tracewright_run_drc",),
        prompts=("tracewright-operator", "tracewright-steward"),
        skills=("tracewright-operations",),
    ),
)
