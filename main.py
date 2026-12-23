#!/usr/bin/env python3
"""Elevator excuse one-liner entry for make.fun.

Writes a single first-person English excuse (<=160 characters) to
$OUTPUT_DIR/entry.txt. Standard library only.
"""

import os
from pathlib import Path

LINE = (
    "I stopped between floors because the third-floor laundry guy was "
    "waiting again, and I refuse to be his one-floor taxi for a basket "
    "of warm, damp socks."
)


def validate(line: str) -> str:
    """Enforce the brief: one line, English excuse, at most 160 chars."""
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single non-empty line")
    if len(line) > 160:
        raise ValueError(f"entry is {len(line)} chars, limit is 160")
    return line


def main() -> None:
    line = validate(LINE)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    tmp = output_dir / ".entry.txt.tmp"
    tmp.write_text(line + "\n", encoding="utf-8")
    os.replace(tmp, target)


if __name__ == "__main__":
    main()
