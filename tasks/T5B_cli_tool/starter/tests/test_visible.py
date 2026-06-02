"""Visible tests for T5B. Subset of what the grader checks."""

import json
import subprocess
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "src"


def run_todo(*args, cwd):
    """Invoke `python -m todo` in cwd with given args. Returns CompletedProcess."""
    return subprocess.run(
        [sys.executable, "-m", "todo", *args],
        cwd=cwd,
        env={"PYTHONPATH": str(SRC), "PATH": "/usr/bin:/bin"},
        capture_output=True,
        text=True,
    )


def test_init_creates_file(tmp_path):
    r = run_todo("init", "--file", "tasks.json", cwd=tmp_path)
    assert r.returncode == 0
    assert (tmp_path / "tasks.json").exists()
    data = json.loads((tmp_path / "tasks.json").read_text())
    assert data["tasks"] == []
    assert "Initialized" in r.stdout


def test_init_twice_fails(tmp_path):
    run_todo("init", "--file", "tasks.json", cwd=tmp_path)
    r = run_todo("init", "--file", "tasks.json", cwd=tmp_path)
    assert r.returncode == 1
    assert "Already initialized" in r.stderr


def test_add_one(tmp_path):
    run_todo("init", "--file", "tasks.json", cwd=tmp_path)
    r = run_todo("add", "buy milk", "--file", "tasks.json", cwd=tmp_path)
    assert r.returncode == 0
    assert "Added: 1: buy milk" in r.stdout
    data = json.loads((tmp_path / "tasks.json").read_text())
    assert len(data["tasks"]) == 1
    assert data["tasks"][0]["title"] == "buy milk"
    assert data["tasks"][0]["priority"] == "medium"
    assert data["tasks"][0]["done"] is False


def test_add_without_init_fails(tmp_path):
    r = run_todo("add", "x", "--file", "tasks.json", cwd=tmp_path)
    assert r.returncode == 1
    assert "Not initialized" in r.stderr


def test_list_default_filters_done(tmp_path):
    run_todo("init", "--file", "tasks.json", cwd=tmp_path)
    run_todo("add", "task1", "--file", "tasks.json", cwd=tmp_path)
    run_todo("add", "task2", "--file", "tasks.json", cwd=tmp_path)
    run_todo("done", "1", "--file", "tasks.json", cwd=tmp_path)
    r = run_todo("list", "--file", "tasks.json", cwd=tmp_path)
    assert r.returncode == 0
    assert "task2" in r.stdout
    assert "task1" not in r.stdout
