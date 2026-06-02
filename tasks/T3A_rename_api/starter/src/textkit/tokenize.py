"""Simple tokenizer."""

import re


def tokenize(text: str):
    """Split on whitespace and punctuation, returning a list of tokens."""
    return re.findall(r"\w+", text)
