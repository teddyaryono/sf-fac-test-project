"""Tiny calculator module for Software Factory staging runs."""


def add(a: int, b: int) -> int:
    """Return a plus b."""
    return a + b


def subtract(a: int, b: int) -> int:
    """Return a minus b."""
    return a - b


def is_even(a: int) -> bool:
    """Return True if a is even."""
    return a % 2 == 0
