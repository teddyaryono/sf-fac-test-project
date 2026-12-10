"""Tiny calculator module for Software Factory staging runs."""


def add(a: int, b: int) -> int:
    """Return a plus b."""
    return a + b


def subtract(a: int, b: int) -> int:
    """Return a minus b."""
    return a - b


def maximum(a: int, b: int) -> int:
    """Return the larger of a and b."""
    return a if a >= b else b
