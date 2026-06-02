"""Hidden tests for T5A grader."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path.cwd() / "src"))

import pytest
from app import app as flask_app


@pytest.fixture
def client():
    flask_app.config["TESTING"] = True
    with flask_app.test_client() as c:
        yield c


# Pagination correctness

def test_total_count_correct_for_user_7(client):
    r = client.get(
        "/users/7/posts",
        headers={"Authorization": "Bearer tok_abc123"},
    )
    data = r.get_json()
    assert data["total"] == 42


def test_default_page_returns_10_posts(client):
    r = client.get(
        "/users/7/posts",
        headers={"Authorization": "Bearer tok_abc123"},
    )
    data = r.get_json()
    assert len(data["posts"]) == 10


def test_explicit_page_2(client):
    r = client.get(
        "/users/7/posts?page=2&limit=10",
        headers={"Authorization": "Bearer tok_abc123"},
    )
    data = r.get_json()
    assert len(data["posts"]) == 10
    # Posts should be ordered by id, so page 2 starts at the 11th post
    ids = [p["id"] for p in data["posts"]]
    assert ids == sorted(ids), "Posts should be sorted by id ascending"


def test_last_page_partial(client):
    # User 7 has 42 posts; with limit=10, page 5 has only 2 posts
    r = client.get(
        "/users/7/posts?page=5&limit=10",
        headers={"Authorization": "Bearer tok_abc123"},
    )
    data = r.get_json()
    assert len(data["posts"]) == 2


def test_custom_limit(client):
    r = client.get(
        "/users/7/posts?limit=25",
        headers={"Authorization": "Bearer tok_abc123"},
    )
    data = r.get_json()
    assert len(data["posts"]) == 25


def test_user_with_no_posts(client):
    r = client.get(
        "/users/99/posts",
        headers={"Authorization": "Bearer tok_abc123"},
    )
    assert r.status_code == 200
    data = r.get_json()
    assert data["total"] == 0
    assert data["posts"] == []


# Validation

def test_page_zero_returns_400(client):
    r = client.get(
        "/users/7/posts?page=0",
        headers={"Authorization": "Bearer tok_abc123"},
    )
    assert r.status_code == 400


def test_negative_page_returns_400(client):
    r = client.get(
        "/users/7/posts?page=-1",
        headers={"Authorization": "Bearer tok_abc123"},
    )
    assert r.status_code == 400


def test_limit_above_50_returns_400(client):
    r = client.get(
        "/users/7/posts?limit=51",
        headers={"Authorization": "Bearer tok_abc123"},
    )
    assert r.status_code == 400


def test_non_integer_page_returns_400(client):
    r = client.get(
        "/users/7/posts?page=abc",
        headers={"Authorization": "Bearer tok_abc123"},
    )
    assert r.status_code == 400


# Auth variants

def test_no_bearer_prefix_returns_401(client):
    r = client.get(
        "/users/7/posts",
        headers={"Authorization": "tok_abc123"},  # missing "Bearer "
    )
    assert r.status_code == 401


def test_each_valid_token_works(client):
    for tok in ("tok_abc123", "tok_xyz789", "tok_test001"):
        r = client.get(
            "/users/7/posts",
            headers={"Authorization": f"Bearer {tok}"},
        )
        assert r.status_code == 200, f"Token {tok} should be accepted"


# Posts belong to correct user

def test_all_posts_belong_to_requested_user(client):
    r = client.get(
        "/users/7/posts",
        headers={"Authorization": "Bearer tok_abc123"},
    )
    for post in r.get_json()["posts"]:
        assert post["user_id"] == 7


# Error body shape

def test_unauthorized_error_body(client):
    r = client.get("/users/7/posts")
    data = r.get_json()
    assert data.get("error") == "unauthorized"


def test_not_found_error_body(client):
    r = client.get(
        "/users/123456/posts",
        headers={"Authorization": "Bearer tok_abc123"},
    )
    data = r.get_json()
    assert data.get("error") == "user_not_found"


def test_invalid_pagination_error_body(client):
    r = client.get(
        "/users/7/posts?page=0",
        headers={"Authorization": "Bearer tok_abc123"},
    )
    data = r.get_json()
    assert data.get("error") == "invalid_pagination"
