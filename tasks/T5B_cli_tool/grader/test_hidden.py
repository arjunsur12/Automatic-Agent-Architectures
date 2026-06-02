"""Hidden tests for T5B grader."""

import json
import os
import subprocess
import sys
from pathlib import Path


SRC = Path.cwd() / "src"


def run_todo(*args, cwd):
    return subprocess.run(
        [sys.executable, "-m", "todo", *args],
        cwd=cwd,
        env={"PYTHONPATH": str(SRC), "PATH": "/usr/bin:/bin"},
        capture_output=True,
        text=True,
    )


# ---- init ----

def test_init_creates_empty_file(tmp_path):
    r = run_todo("init", "--file", "tasks.json", cwd=tmp_path)
    assert r.returncode == 0
    data = json.loads((tmp_path / "tasks.json").read_text())
    assert data["tasks"] == []


def test_init_stdout_format(tmp_path):
    r = run_todo("init", "--file", "tasks.json", cwd=tmp_path)
    assert "Initialized" in r.stdout
    assert "tasks.json" in r.stdout


def test_init_twice_returns_1(tmp_path):
    run_todo("init", "--file", "t.json", cwd=tmp_path)
    r = run_todo("init", "--file", "t.json", cwd=tmp_path)
    assert r.returncode == 1


def test_init_twice_writes_to_stderr(tmp_path):
    run_todo("init", "--file", "t.json", cwd=tmp_path)
    r = run_todo("init", "--file", "t.json", cwd=tmp_path)
    assert "Already initialized" in r.stderr


# ---- add ----

def test_add_assigns_id_1_first(tmp_path):
    run_todo("init", "--file", "t.json", cwd=tmp_path)
    run_todo("add", "first", "--file", "t.json", cwd=tmp_path)
    data = json.loads((tmp_path / "t.json").read_text())
    assert data["tasks"][0]["id"] == 1


def test_add_increments_ids(tmp_path):
    run_todo("init", "--file", "t.json", cwd=tmp_path)
    run_todo("add", "a", "--file", "t.json", cwd=tmp_path)
    run_todo("add", "b", "--file", "t.json", cwd=tmp_path)
    run_todo("add", "c", "--file", "t.json", cwd=tmp_path)
    data = json.loads((tmp_path / "t.json").read_text())
    ids = [t["id"] for t in data["tasks"]]
    assert ids == [1, 2, 3]


def test_add_with_priority(tmp_path):
    run_todo("init", "--file", "t.json", cwd=tmp_path)
    run_todo("add", "urgent", "--priority", "high", "--file", "t.json", cwd=tmp_path)
    data = json.loads((tmp_path / "t.json").read_text())
    assert data["tasks"][0]["priority"] == "high"


def test_add_default_priority_medium(tmp_path):
    run_todo("init", "--file", "t.json", cwd=tmp_path)
    run_todo("add", "normal", "--file", "t.json", cwd=tmp_path)
    data = json.loads((tmp_path / "t.json").read_text())
    assert data["tasks"][0]["priority"] == "medium"


def test_add_invalid_priority(tmp_path):
    run_todo("init", "--file", "t.json", cwd=tmp_path)
    r = run_todo("add", "x", "--priority", "extreme", "--file", "t.json", cwd=tmp_path)
    assert r.returncode == 2  # argparse error code


def test_add_without_init(tmp_path):
    r = run_todo("add", "x", "--file", "missing.json", cwd=tmp_path)
    assert r.returncode == 1
    assert "Not initialized" in r.stderr


# ---- list ----

def test_list_empty(tmp_path):
    run_todo("init", "--file", "t.json", cwd=tmp_path)
    r = run_todo("list", "--file", "t.json", cwd=tmp_path)
    assert r.returncode == 0
    assert "No tasks" in r.stdout


def test_list_shows_open_tasks(tmp_path):
    run_todo("init", "--file", "t.json", cwd=tmp_path)
    run_todo("add", "todo", "--file", "t.json", cwd=tmp_path)
    r = run_todo("list", "--file", "t.json", cwd=tmp_path)
    assert "todo" in r.stdout


def test_list_default_hides_done(tmp_path):
    run_todo("init", "--file", "t.json", cwd=tmp_path)
    run_todo("add", "open", "--file", "t.json", cwd=tmp_path)
    run_todo("add", "closed", "--file", "t.json", cwd=tmp_path)
    run_todo("done", "2", "--file", "t.json", cwd=tmp_path)
    r = run_todo("list", "--file", "t.json", cwd=tmp_path)
    assert "open" in r.stdout
    assert "closed" not in r.stdout


def test_list_all_shows_done(tmp_path):
    run_todo("init", "--file", "t.json", cwd=tmp_path)
    run_todo("add", "open", "--file", "t.json", cwd=tmp_path)
    run_todo("add", "closed", "--file", "t.json", cwd=tmp_path)
    run_todo("done", "2", "--file", "t.json", cwd=tmp_path)
    r = run_todo("list", "--all", "--file", "t.json", cwd=tmp_path)
    assert "open" in r.stdout
    assert "closed" in r.stdout


def test_list_filter_by_priority(tmp_path):
    run_todo("init", "--file", "t.json", cwd=tmp_path)
    run_todo("add", "low_task", "--priority", "low", "--file", "t.json", cwd=tmp_path)
    run_todo("add", "high_task", "--priority", "high", "--file", "t.json", cwd=tmp_path)
    r = run_todo("list", "--priority", "high", "--file", "t.json", cwd=tmp_path)
    assert "high_task" in r.stdout
    assert "low_task" not in r.stdout


# ---- done ----

def test_done_marks_task(tmp_path):
    run_todo("init", "--file", "t.json", cwd=tmp_path)
    run_todo("add", "x", "--file", "t.json", cwd=tmp_path)
    r = run_todo("done", "1", "--file", "t.json", cwd=tmp_path)
    assert r.returncode == 0
    data = json.loads((tmp_path / "t.json").read_text())
    assert data["tasks"][0]["done"] is True


def test_done_nonexistent_id(tmp_path):
    run_todo("init", "--file", "t.json", cwd=tmp_path)
    r = run_todo("done", "99", "--file", "t.json", cwd=tmp_path)
    assert r.returncode == 1
    assert "Not found" in r.stderr


def test_done_without_init(tmp_path):
    r = run_todo("done", "1", "--file", "missing.json", cwd=tmp_path)
    assert r.returncode == 1
    assert "Not initialized" in r.stderr


def test_done_stdout_format(tmp_path):
    run_todo("init", "--file", "t.json", cwd=tmp_path)
    run_todo("add", "x", "--file", "t.json", cwd=tmp_path)
    r = run_todo("done", "1", "--file", "t.json", cwd=tmp_path)
    assert "Done: 1" in r.stdout
