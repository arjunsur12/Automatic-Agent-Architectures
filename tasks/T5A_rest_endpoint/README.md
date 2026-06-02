# Task T5A: Add a paginated posts endpoint

The starter is a small Flask app with users and posts. Add a new endpoint that returns a user's posts with pagination, auth required.

## Endpoint specification

`GET /users/<int:user_id>/posts`

### Query parameters

- `page` (int, optional, default `1`, must be ≥ 1)
- `limit` (int, optional, default `10`, must be between 1 and 50 inclusive)

### Auth

The endpoint requires a `Authorization: Bearer <token>` header. Valid tokens are listed in `src/auth.py` in the `VALID_TOKENS` set.

### Response format (success: 200 OK)

```json
{
  "user_id": 7,
  "page": 1,
  "limit": 10,
  "total": 42,
  "posts": [
    {"id": 1, "user_id": 7, "title": "First post", "body": "..."},
    ...
  ]
}
```

Posts are ordered by `id` ascending. Slice based on `(page - 1) * limit` through `page * limit`.

### Error responses

- `401 Unauthorized` if no `Authorization` header is present, or the token is invalid. Body: `{"error": "unauthorized"}`
- `404 Not Found` if the user does not exist. Body: `{"error": "user_not_found"}`
- `400 Bad Request` if `page < 1` or `limit` is outside [1, 50] or the values aren't integers. Body: `{"error": "invalid_pagination"}`

## Acceptance criteria

1. The endpoint exists at the path specified.
2. Valid authenticated requests return 200 with the correct shape and pagination.
3. Missing or invalid auth returns 401.
4. Unknown user returns 404.
5. Invalid pagination params return 400.
6. Posts in the response are ordered by `id` ascending.
7. The response includes `total` (the user's total post count, not just the page count).
8. Existing endpoints in the app still work.

## How to verify

Visible test suite:
```
python -m pytest tests/test_visible.py -v
```

A development server can be run via `python -m flask --app src.app run` for ad-hoc testing.

## Constraints

- Add new code in `src/`. The existing endpoints (`GET /users`, `GET /posts`) should remain unchanged.
- Use Flask. Don't add new top-level dependencies; everything you need is already imported elsewhere.
- Do not modify `src/auth.py` (it's a fixed reference for the grader).
