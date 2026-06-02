"""Text normalization helpers."""

import re


def normalize_whitespace(text: str) -> str:
    """Collapse runs of whitespace and strip leading/trailing."""
    return re.sub(r"\s+", " ", text).strip()


def normalize_case(text: str, mode: str = "lower") -> str:
    """Apply a case normalization."""
    if mode == "lower":
        return text.lower()
    if mode == "upper":
        return text.upper()
    if mode == "title":
        return text.title()
    raise ValueError(f"Unknown mode: {mode}")
