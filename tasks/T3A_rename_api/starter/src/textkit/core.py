"""Core text processing entry point."""

from .normalize import normalize_whitespace, normalize_case
from .tokenize import tokenize


def process_text(text: str, lowercase: bool = True, tokens: bool = False):
    """Process raw text: normalize whitespace, optionally lowercase, optionally tokenize.

    Returns a string by default, or a list of tokens if `tokens=True`.
    """
    cleaned = normalize_whitespace(text)
    if lowercase:
        cleaned = normalize_case(cleaned, mode="lower")
    if tokens:
        return tokenize(cleaned)
    return cleaned


def process_text_batch(texts):
    """Apply process_text to each string in the input iterable."""
    return [process_text(t) for t in texts]
