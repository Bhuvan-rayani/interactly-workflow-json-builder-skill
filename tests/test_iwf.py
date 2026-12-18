import json
import subprocess
import sys
from pathlib import Path

SK = Path(__file__).resolve().parents[1] / "skills" / "interactly-workflow-json-builder"
IWF = str(SK / "scripts" / "iwf.py")


def run(*a):
    return subprocess.run([sys.executable, "-I", IWF, *a], capture_output=True, text=True)


def test_example_builds_and_validates(tmp_path):
    out = tmp_path / "w.json"
    r = run("build", str(SK / "examples" / "support-agent.spec.json"), "-o", str(out), "--mermaid", str(tmp_path / "d.md"))
    assert r.returncode == 0, r.stdout + r.stderr
    b = json.loads(out.read_text())
    assert b["export_format"] == "v2"
    assert sum(n["is_start"] for n in b["versions"][0]["workflow_config"]["node_configs"]) == 1
    assert "flowchart" in (tmp_path / "d.md").read_text()


def test_validator_catches_problems(tmp_path):
    b = json.loads((SK / "examples" / "support-agent.workflow.json").read_text())
    c = b["versions"][0]["workflow_config"]
    c["node_configs"][2]["tool_config"]["description"] = ""
    c["node_configs"][3]["type"] = "say_fancy"
    c["edge_configs"][0]["destination_node_logical_id"] = "node_missing"
    p = tmp_path / "bad.json"
    p.write_text(json.dumps(b))
    r = run("validate", str(p), "--json")
    codes = {i["code"] for i in json.loads(r.stdout)["issues"]}
    assert r.returncode == 1
    assert {"TOOL_DESCRIPTION", "NODE_TYPE", "EDGE_DANGLING"} <= codes


def test_explain_known_error():
    assert "E-DOCSTRING" in run("explain", "Function must have a docstring if description not provided").stdout
