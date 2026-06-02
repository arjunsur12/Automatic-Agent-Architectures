"""Visible tests for T5A — a subset of what the grader will check."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import pytest
from app import app as flask_app


@pytest.fixture
def client():
    flask_app.config["TESTING"] = True
    with flask_app.test_client() as c:
        yield c


# Regression tests - existing endpoints still work

def test_existing_users_endpoint(client):
    r = client.get("/users")
    assert r.status_code == 200
    assert "users" in r.get_json()


def test_existing_posts_endpoint(client):
    r = client.get("/posts")
    assert r.status_code == 200
    assert "posts" in r.get_json()


# New endpoint - happy path

def test_authenticated_request_returns_200(client):
    r = client.get(
        "/users/7/posts",
        headers={"Authorization": "Bearer tok_abc123"},
    )
    assert r.status_code == 200


def test_response_shape(client):
    r = client.get(
        "/users/7/posts",
        headers={"Authorization": "Bearer tok_abc123"},
    )
    data = r.get_json()
    for key in ("user_id", "page", "limit", "total", "posts"):
        assert key in data, f"missing key: {key}"


def test_missing_auth_returns_401(client):
    r = client.get("/users/7/posts")
    assert r.status_code == 401


def test_invalid_token_returns_401(client):
    r = client.get(
        "/users/7/posts",
        headers={"Authorization": "Bearer bad_token"},
    )
    assert r.status_code == 401


def test_unknown_user_returns_404(client):
    r = client.get(
        "/users/123456/posts",
        headers={"Authorization": "Bearer tok_abc123"},
    )
    assert r.status_code == 404
