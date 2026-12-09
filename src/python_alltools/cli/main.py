"""Command-line interface for common platform tasks."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Sequence

from python_alltools import __version__
from python_alltools.cybersecurity.hashing import sha256_file
from python_alltools.data_science.csv_tools import profile_csv
from python_alltools.development.inspector import inspect_file
from python_alltools.runtime.session import RuntimeSession


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python-alltools",
        description="A unified command-line interface for Python AllTools.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="List registered built-in tools")

    inspect = commands.add_parser("inspect", help="Statically inspect a Python source file")
    inspect.add_argument("path", type=Path)

    hash_command = commands.add_parser("hash", help="Calculate a file SHA-256 digest")
    hash_command.add_argument("path", type=Path)

    csv_command = commands.add_parser("csv-summary", help="Profile a CSV file")
    csv_command.add_argument("path", type=Path)
    csv_command.add_argument("--sample-size", type=int, default=5)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the CLI and return a process exit code."""
    args = _parser().parse_args(argv)
    try:
        if args.command == "list":
            with RuntimeSession() as session:
                for spec in session.registry.list_tools():
                    print(f"{spec.name:<24} {spec.description}")
            return 0
        if args.command == "inspect":
            print(json.dumps(inspect_file(args.path).to_dict(), indent=2))
            return 0
        if args.command == "hash":
            print(sha256_file(args.path))
            return 0
        if args.command == "csv-summary":
            profile = profile_csv(args.path, sample_size=args.sample_size)
            print(json.dumps(profile.to_dict(), indent=2))
            return 0
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
