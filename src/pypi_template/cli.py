"""Command-line interface for the example package."""

from __future__ import annotations

import argparse
from collections.abc import Sequence

from pypi_template.core import greet


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line argument parser."""
    parser = argparse.ArgumentParser(description="Example CLI shipped by the PyPI template")
    parser.add_argument("name", nargs="?", default="world", help="name to greet")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command-line interface."""
    args = build_parser().parse_args(argv)
    print(greet(args.name))
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
