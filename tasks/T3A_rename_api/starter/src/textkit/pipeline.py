"""Higher-level text pipelines that chain core operations."""

from .core import process_text, process_text_batch


def basic_pipeline(text: str) -> list:
    """Default pipeline: process_text then split into sentences."""
    cleaned = process_text(text, lowercase=False)
    return [s.strip() for s in cleaned.split(".") if s.strip()]


def bulk_clean(texts):
    """Run process_text over a list, dropping empties."""
    return [t for t in process_text_batch(texts) if t]
