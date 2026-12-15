"""Core pure-Python helpers for the ``example-python`` reference workspace."""

from __future__ import annotations

__version__ = "0.0.0"

__all__ = ["__version__", "add", "greet"]


def greet(name: str) -> str:
    """Return a normalized greeting for *name*.

    Args:
        name: Recipient name (leading and trailing whitespace is trimmed).

    Returns:
        A greeting string addressed to *name*, or ``"Hello, world!"`` when blank.
    """
    cleaned = name.strip()
    return f"Hello, {cleaned}!" if cleaned else "Hello, world!"


def add(left: int, right: int) -> int:
    """Return the sum of *left* and *right*."""
    return left + right
