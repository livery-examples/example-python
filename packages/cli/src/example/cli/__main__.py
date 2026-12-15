"""CLI entry point for ``example-cli``."""

from __future__ import annotations

from collections.abc import Sequence

from example.cli import format_greeting


def main(argv: Sequence[str] | None = None) -> int:
    """Print a greeting for the first argument, or ``world`` when omitted."""
    args = list(argv) if argv is not None else []
    target = args[0] if args else "world"
    print(format_greeting(target))
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
