"""Fixture tests of the fabrication check (CONN-TRACEWRIGHT-CONNECTOR-R004)."""

import json
from pathlib import Path

import pytest
from scion_sdk.exceptions import RefusalError

from tracewright_connector.api_client import Api

# A fabricator capability profile in the KiCad custom rule language: the published minimums.
FAB_RULES = """(version 1)
(rule "fab minimum track width" (constraint track_width (min 0.127mm)))
(rule "fab minimum clearance" (constraint clearance (min 0.127mm)))
(rule "fab minimum drill" (constraint hole_size (min 0.3mm)))
"""

# The shape `kicad-cli pcb drc --format json` writes: a violations array of typed findings.
DRC_REPORT = {
    "violations": [
        {
            "type": "track_width",
            "severity": "error",
            "description": "Track width too small",
        }
    ],
    "unconnected_items": [],
}


def _fake(tmp_path: Path, body: str) -> str:
    script = tmp_path / "fake-cli"
    script.write_text("#!/bin/sh\n" + body + "\n", encoding="utf-8")
    script.chmod(0o755)
    return str(script)


# spec: CONN-TRACEWRIGHT-CONNECTOR-R004
@pytest.mark.spec("CONN-TRACEWRIGHT-CONNECTOR-R004")
def test_fabrication_vectors_run_their_commands(tmp_path, monkeypatch):
    argv = tmp_path / "argv.txt"
    seen = tmp_path / "seen.txt"
    report = tmp_path / "report.fixture.json"
    report.write_text(json.dumps(DRC_REPORT), encoding="utf-8")
    monkeypatch.setenv("RECORD_PATH", str(argv))
    monkeypatch.setenv("SEEN_PATH", str(seen))
    monkeypatch.setenv(
        "TRACEWRIGHT_COMMAND",
        _fake(
            tmp_path,
            'printf "%s\\n" "$@" > "$RECORD_PATH";'
            ' cat fab.kicad_pcb fab.kicad_dru > "$SEEN_PATH";'
            f" cp {report} fab_drc.json",
        ),
    )

    result = Api().fab_check("(kicad_pcb)\n", FAB_RULES)

    assert argv.read_text().splitlines() == [
        "pcb",
        "drc",
        "--severity-all",
        "--format",
        "json",
        "--output",
        "fab_drc.json",
        "fab.kicad_pcb",
    ]
    assert seen.read_text() == "(kicad_pcb)\n" + FAB_RULES
    assert json.loads(result["artifacts"]["fab_drc.json"]) == DRC_REPORT


# spec: CONN-TRACEWRIGHT-CONNECTOR-R004
@pytest.mark.spec("CONN-TRACEWRIGHT-CONNECTOR-R004")
def test_a_fabrication_check_without_its_inputs_refuses_before_the_run(
    tmp_path, monkeypatch
):
    ran = tmp_path / "ran.txt"
    monkeypatch.setenv("RECORD_PATH", str(ran))
    monkeypatch.setenv(
        "TRACEWRIGHT_COMMAND", _fake(tmp_path, 'echo ran > "$RECORD_PATH"')
    )
    for board, rules in (("", FAB_RULES), ("(kicad_pcb)", "")):
        with pytest.raises(RefusalError) as error:
            Api().fab_check(board, rules)
        assert error.value.reason == "INVALID_ARGUMENT"
    assert not ran.exists()


# spec: CONN-TRACEWRIGHT-CONNECTOR-R004
@pytest.mark.spec("CONN-TRACEWRIGHT-CONNECTOR-R004")
def test_the_fabrication_check_is_distinct_from_the_generic_drc(tmp_path, monkeypatch):
    argv = tmp_path / "argv.txt"
    monkeypatch.setenv("RECORD_PATH", str(argv))
    monkeypatch.setenv(
        "TRACEWRIGHT_COMMAND", _fake(tmp_path, 'printf "%s\\n" "$@" > "$RECORD_PATH"')
    )
    Api().run_drc("board.kicad_pcb")
    generic = argv.read_text().splitlines()
    Api().fab_check("(kicad_pcb)", FAB_RULES)
    assert argv.read_text().splitlines() != generic
    assert "fab.kicad_pcb" in argv.read_text()
