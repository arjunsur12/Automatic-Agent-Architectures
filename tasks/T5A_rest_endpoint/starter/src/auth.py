"""Auth module — do not modify."""

VALID_TOKENS = {
    "tok_abc123",
    "tok_xyz789",
    "tok_test001",
}


def is_valid_token(token: str) -> bool:
    return token in VALID_TOKENS
