"""String manipulation helpers."""


def slugify(text):
    """Convert text to a URL-safe slug."""
    return text.lower().replace(" ", "-")


def truncate(text, n):
    if len(text) <= n:
        return text
    return text[:n - 3] + "..."
