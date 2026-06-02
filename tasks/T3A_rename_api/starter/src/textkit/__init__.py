"""textkit — small text processing utilities."""

from .core import process_text
from .tokenize import tokenize
from .normalize import normalize_whitespace, normalize_case

__all__ = ["process_text", "tokenize", "normalize_whitespace", "normalize_case"]
