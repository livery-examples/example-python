"""Command-line interface package depending on ``example.core``."""

from __future__ import annotations

from example.core import greet

__version__ = "0.0.0"

__all__ = ["__version__", "format_greeting"]


def format_greeting(name: str = "world") -> str:
    """Format a CLI greeting using [example.core.greet][]."""
    return greet(name)
