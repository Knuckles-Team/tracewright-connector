"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

RUN_ERC_CONTRACTS = (
    ToolUseContract(
        "tracewright-run-erc",
        (
            ToolStep(
                "tracewright_run_erc",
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
RUN_ERC_LINKS = (
    SurfaceLink(
        "tracewright-run-erc",
        tools=("tracewright_run_erc",),
        prompts=("tracewright-operator", "tracewright-steward"),
        skills=("tracewright-operations",),
    ),
)
