"""Tests of the Tracewright CLI vectors. SDK behavior is tested by the SDK plugin."""

from pathlib import Path

import pytest
from scion_sdk.exceptions import RefusalError

from tracewright_connector.api_client import Api
from tracewright_connector.connector_contracts import CONTRACTS


def _fake(tmp_path: Path, body: str) -> str:
    """A fake executable that runs `body` as a shell script."""
    script = tmp_path / "fake-cli"
    script.write_text("#!/bin/sh\n" + body + "\n", encoding="utf-8")
    script.chmod(0o755)
    return str(script)


# spec: CONN-TRACEWRIGHT-CONNECTOR-R001
@pytest.mark.spec("CONN-TRACEWRIGHT-CONNECTOR-R001")
def test_each_operation_calls_its_endpoint(tmp_path, monkeypatch):
    record = tmp_path / "argv.txt"
    monkeypatch.setenv("RECORD_PATH", str(record))
    monkeypatch.setenv(
        "TRACEWRIGHT_COMMAND", _fake(tmp_path, 'printf "%s\\n" "$@" > "$RECORD_PATH"')
    )
    Api().run_erc("x")
    assert record.read_text().splitlines() == ["sch", "erc", "--severity-all", "x"]
    Api().run_drc("x")
    assert record.read_text().splitlines() == ["pcb", "drc", "--severity-all", "x"]
    Api().export_netlist("x")
    assert record.read_text().splitlines() == [
        "sch",
        "export",
        "netlist",
        "--output",
        "{schematic}.net",
    ]
    Api().export_bom("x")
    assert record.read_text().splitlines() == [
        "sch",
        "export",
        "bom",
        "--output",
        "{schematic}.bom.csv",
    ]
    Api().export_gerbers("x")
    assert record.read_text().splitlines() == [
        "pcb",
        "export",
        "gerbers",
        "--output",
        "{board}_gerbers",
    ]
    Api().export_drill("x")
    assert record.read_text().splitlines() == [
        "pcb",
        "export",
        "drill",
        "--output",
        "{board}.gbrdrl",
    ]
    Api().export_pos("x")
    assert record.read_text().splitlines() == [
        "pcb",
        "export",
        "pos",
        "--output",
        "{board}.pos",
    ]
    Api().export_step("x")
    assert record.read_text().splitlines() == [
        "pcb",
        "export",
        "step",
        "--output",
        "{board}.step",
    ]
    Api().export_glb("x")
    assert record.read_text().splitlines() == [
        "pcb",
        "export",
        "glb",
        "--output",
        "{board}.glb",
    ]
    Api().fab_check("x", "x")
    assert record.read_text().splitlines() == [
        "pcb",
        "drc",
        "--severity-all",
        "--format",
        "json",
        "--output",
        "fab_drc.json",
        "fab.kicad_pcb",
    ]


# spec: CONN-TRACEWRIGHT-CONNECTOR-R001
@pytest.mark.spec("CONN-TRACEWRIGHT-CONNECTOR-R001")
def test_the_run_is_bounded_by_the_timeout_setting(tmp_path, monkeypatch):
    monkeypatch.setenv("TRACEWRIGHT_COMMAND", _fake(tmp_path, "sleep 30"))
    monkeypatch.setenv("TRACEWRIGHT_TIMEOUT", "1")
    with pytest.raises(RefusalError) as error:
        Api().fab_check("x", "x")
    assert error.value.reason == "TIMEOUT"


# spec: CONN-TRACEWRIGHT-CONNECTOR-R001
@pytest.mark.spec("CONN-TRACEWRIGHT-CONNECTOR-R001")
def test_the_run_is_sandboxed_and_the_sandbox_is_cleaned(tmp_path, monkeypatch):
    record = tmp_path / "sandbox.txt"
    monkeypatch.setenv("RECORD_PATH", str(record))
    monkeypatch.setenv("TRACEWRIGHT_COMMAND", _fake(tmp_path, 'pwd > "$RECORD_PATH"'))
    Api().fab_check("x", "x")
    sandbox = Path(record.read_text().strip())
    assert sandbox != Path.cwd()
    assert not sandbox.exists()


# spec: CONN-TRACEWRIGHT-CONNECTOR-R001
@pytest.mark.spec("CONN-TRACEWRIGHT-CONNECTOR-R001")
def test_artifacts_are_collected_from_the_sandbox(tmp_path, monkeypatch):
    record = tmp_path / "input.txt"
    monkeypatch.setenv("RECORD_PATH", str(record))
    monkeypatch.setenv(
        "TRACEWRIGHT_COMMAND", _fake(tmp_path, "printf raw > artifact.json")
    )
    result = Api().run_erc("x")
    assert result["artifacts"] == {"artifact.json": "raw"}


# spec: CONN-TRACEWRIGHT-CONNECTOR-R002
@pytest.mark.spec("CONN-TRACEWRIGHT-CONNECTOR-R002")
def test_every_contract_step_declares_its_refusals():
    for contract in CONTRACTS:
        for step in contract.steps:
            assert step.refusals, f"{contract.task}: {step.tool} declares no refusal"


# spec: CONN-TRACEWRIGHT-CONNECTOR-R002
@pytest.mark.spec("CONN-TRACEWRIGHT-CONNECTOR-R002")
def test_an_empty_argument_refuses_before_the_run(tmp_path, monkeypatch):
    record = tmp_path / "argv.txt"
    monkeypatch.setenv("RECORD_PATH", str(record))
    monkeypatch.setenv(
        "TRACEWRIGHT_COMMAND", _fake(tmp_path, 'printf "%s\\n" "$@" > "$RECORD_PATH"')
    )
    with pytest.raises(RefusalError) as error:
        Api().run_erc("")
    assert error.value.reason == "INVALID_ARGUMENT"
    assert not record.exists()
