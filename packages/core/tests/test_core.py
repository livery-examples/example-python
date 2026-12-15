"""Unit tests for ``example.core``."""

from __future__ import annotations

from importlib.metadata import version

from example.core import __version__, add, greet


def test_greet_and_add() -> None:
    assert greet("  willem  ") == "Hello, willem!"
    assert greet("   ") == "Hello, world!"
    assert add(2, 3) == 5
    assert __version__ == version("example-core")
