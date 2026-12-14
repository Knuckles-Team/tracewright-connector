"""The Tracewright CLI vectors, generated from the connector brief.

The SDK serves one MCP tool per public method. Every run is bounded by a timeout
setting, runs in a sandbox the run creates and cleans, and collects the declared
artifact patterns from the sandbox into the result.
"""

import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any

from scion_sdk.config import setting
from scion_sdk.exceptions import RefusalError


def _require_argument(value: str, name: str) -> None:
    """Refuse an empty argument with the code the contracts declare, before any run."""
    if value == "":
        raise RefusalError("INVALID_ARGUMENT", f"the argument {name!r} is empty")


def _command() -> str:
    """The executable name, from the setting with the brief's default."""
    name = setting("TRACEWRIGHT_COMMAND", "kicad-cli")
    if shutil.which(name) is None:
        raise RefusalError("CLI_NOT_FOUND", f"the executable {name!r} is not on PATH")
    return name


def _run(
    vector: list[str], inputs: dict[str, str], artifacts: tuple[str, ...]
) -> dict[str, Any]:
    """One bounded run in the sandbox the run creates; the artifacts come back by name."""
    bound = setting("TRACEWRIGHT_TIMEOUT", 300)
    with tempfile.TemporaryDirectory(prefix="tracewright-") as sandbox:
        root = Path(sandbox)
        for file, text in inputs.items():
            (root / file).write_text(text, encoding="utf-8")
        try:
            done = subprocess.run(
                [_command(), *vector],
                cwd=root,
                timeout=bound,
                capture_output=True,
                text=True,
                check=False,
            )
        except subprocess.TimeoutExpired:
            raise RefusalError(
                "TIMEOUT", f"the run exceeded {bound} seconds and was killed"
            ) from None
        found = {}
        for pattern in artifacts:
            for path in sorted(root.glob(pattern)):
                found[path.name] = path.read_text(encoding="utf-8", errors="replace")
        return {"exit_code": done.returncode, "stdout": done.stdout, "artifacts": found}


class Api:
    """One method per Tracewright CLI vector."""

    def run_erc(self, schematic: str) -> dict[str, Any]:
        """Run the KiCad electrical rules check on a schematic."""
        _require_argument(schematic, "schematic")
        return _run(
            ["sch", "erc", "--severity-all", schematic],
            inputs={},
            artifacts=("*.json",),
        )

    def run_drc(self, board: str) -> dict[str, Any]:
        """Run the KiCad design rules check on a board."""
        _require_argument(board, "board")
        return _run(
            ["pcb", "drc", "--severity-all", board],
            inputs={},
            artifacts=("*.json",),
        )

    def export_netlist(self, schematic: str) -> dict[str, Any]:
        """Export the schematic netlist."""
        _require_argument(schematic, "schematic")
        return _run(
            ["sch", "export", "netlist", "--output", "{schematic}.net"],
            inputs={},
            artifacts=(),
        )

    def export_bom(self, schematic: str) -> dict[str, Any]:
        """Export the bill of materials from the schematic."""
        _require_argument(schematic, "schematic")
        return _run(
            ["sch", "export", "bom", "--output", "{schematic}.bom.csv"],
            inputs={},
            artifacts=(),
        )

    def export_gerbers(self, board: str) -> dict[str, Any]:
        """Export the Gerber set from a board."""
        _require_argument(board, "board")
        return _run(
            ["pcb", "export", "gerbers", "--output", "{board}_gerbers"],
            inputs={},
            artifacts=("*.gbr", "*.gbrjob"),
        )

    def export_drill(self, board: str) -> dict[str, Any]:
        """Export the drill files from a board."""
        _require_argument(board, "board")
        return _run(
            ["pcb", "export", "drill", "--output", "{board}.gbrdrl"],
            inputs={},
            artifacts=(),
        )

    def export_pos(self, board: str) -> dict[str, Any]:
        """Export the pick-and-place file from a board."""
        _require_argument(board, "board")
        return _run(
            ["pcb", "export", "pos", "--output", "{board}.pos"],
            inputs={},
            artifacts=(),
        )

    def export_step(self, board: str) -> dict[str, Any]:
        """Export the 3D STEP model of a board."""
        _require_argument(board, "board")
        return _run(
            ["pcb", "export", "step", "--output", "{board}.step"],
            inputs={},
            artifacts=(),
        )

    def export_glb(self, board: str) -> dict[str, Any]:
        """Export the glTF binary model of a board."""
        _require_argument(board, "board")
        return _run(
            ["pcb", "export", "glb", "--output", "{board}.glb"],
            inputs={},
            artifacts=(),
        )

    def fab_check(self, board_file: str, fab_rules: str) -> dict[str, Any]:
        """Check a board against a fabricator capability profile: run the KiCad design rules check with the fabricator's published minimum track width, clearance and drill."""
        _require_argument(board_file, "board_file")
        _require_argument(fab_rules, "fab_rules")
        return _run(
            [
                "pcb",
                "drc",
                "--severity-all",
                "--format",
                "json",
                "--output",
                "fab_drc.json",
                "fab.kicad_pcb",
            ],
            inputs={"fab.kicad_pcb": board_file, "fab.kicad_dru": fab_rules},
            artifacts=("fab_drc.json",),
        )
