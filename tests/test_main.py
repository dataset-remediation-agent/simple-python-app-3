"""Business-logic tests for the CLI dispatcher."""

import pytest

from app.config_store import serialize_config
from app.main import run


def test_run_calc():
    assert run("calc", "2 + 3 * 4") == 14


def test_run_user_found():
    row = run("user", "alice")
    assert row is not None and row[1] == "alice"


def test_run_user_unknown():
    assert run("user", "ghost") is None


def test_run_config_round_trip():
    blob = serialize_config({"name": "prod"})
    assert run("config", blob) == {"name": "prod"}


def test_run_lines(tmp_path):
    f = tmp_path / "sample.txt"
    f.write_text("one\ntwo\nthree\n")
    assert run("lines", str(f)) == 3


def test_run_unknown_command_raises():
    with pytest.raises(ValueError):
        run("nope", "x")
