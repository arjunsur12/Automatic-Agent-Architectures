"""Helpers."""


def format_currency(amount, symbol="$"):
    return f"{symbol}{amount:.2f}"


def used_helper():
    """Called from api.py via... actually nowhere. Trick: looks like it might be used."""
    return True
