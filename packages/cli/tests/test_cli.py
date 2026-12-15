"""Unit tests for ``example.cli``."""

from __future__ import annotations

from importlib.metadata import version

import pytest

from example.cli import __version__, format_greeting
from example.cli.__main__ import main


def test_cli_greeting_and_main(capsys: pytest.CaptureFixture[str]) -> None:
    assert __version__ == version("example-cli")
    assert format_greeting("livery") == "Hello, livery!"
    assert main(["livery"]) == 0
    assert capsys.readouterr().out.strip() == "Hello, livery!"
    assert main([]) == 0
    assert capsys.readouterr().out.strip() == "Hello, world!"
