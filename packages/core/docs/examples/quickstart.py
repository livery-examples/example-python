"""Quickstart example executed by ``examples.pytest``."""

from __future__ import annotations

from example.core import add, greet

assert greet("livery") == "Hello, livery!"
assert add(2, 3) == 5
