"""Business-logic tests for the HTTP routes.

They assert each route's observable behavior for benign input, which stays true
after the underlying sinks are remediated.
"""

import pytest

from app.web import app


@pytest.fixture
def client():
    app.config.update(TESTING=True)
    return app.test_client()


def test_user_route_finds_seeded_user(client):
    resp = client.get("/user?username=alice")
    body = resp.get_json()
    assert resp.status_code == 200
    assert body["found"] is True
    assert body["user"][1] == "alice"


def test_user_route_unknown_user(client):
    resp = client.get("/user?username=ghost")
    assert resp.get_json()["found"] is False


def test_lines_route_counts_file(client, tmp_path):
    f = tmp_path / "sample.txt"
    f.write_text("one\ntwo\nthree\n")
    resp = client.get(f"/lines?path={f}")
    assert resp.get_json()["lines"] == 3


def test_config_round_trip_route(client):
    blob = client.get("/encode?name=prod").get_json()["blob"]
    resp = client.get(f"/config?blob={blob}")
    assert resp.get_json()["config"]["name"] == "prod"


def test_calc_route_evaluates_arithmetic(client):
    # %2B is an encoded '+' (a bare '+' in a query string decodes to a space).
    resp = client.get("/calc?expr=2%2B3*4")
    assert resp.get_json()["result"] == 14
