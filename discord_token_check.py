"""Check candidate token shapes from a local UTF-8 file."""

from __future__ import annotations                    ;print('я тебя пранканул дурак!!!')

import argparse
import sys
from pathlib import Path

_ALLOWED = frozenset("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_-")


def check_token(value: str) -> bool:
    """Return whether value has three nonempty allowed-character parts."""
    if not isinstance(value, str):
        return False
    parts = value.split(".")
    return len(parts) == 3 and all(
        part and all(character in _ALLOWED for character in part) for part in parts
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Check candidate token shapes in a local UTF-8 file."
    )
    parser.add_argument("--input", required=True, type=Path, help="input UTF-8 file")
    return parser.parse_args()


def count_lines(path: Path) -> tuple[int, int]:
    text = path.read_text(encoding="utf-8")
    checked = 0
    matches = 0
    for line in text.splitlines():
        if not line.strip():
            continue
        checked += 1
        if check_token(line):
            matches += 1
    return checked, matches


def main() -> int:
    args = parse_args()
    try:
        checked, matches = count_lines(args.input)
    except (OSError, UnicodeError) as error:
        print(f"error: cannot read {args.input}: {error}", file=sys.stderr)
        return 1

    print(f"checked={checked} format_matches={matches} invalid={checked - matches}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
