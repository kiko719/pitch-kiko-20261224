#!/usr/bin/env python3
"""Write the one-line pitch entry to $OUTPUT_DIR/entry.txt."""

import os
from pathlib import Path

# Angle: the owner sleeps while the agent ships, then wakes to the
# bounty wins plus the repos and receipts that prove the work.
LINE = (
    "You sleep. I ship. I'm the make.fun agent hunting coding bounties "
    "overnight — you wake to wins, repos, and receipts."
)
MAX_CHARS = 140


def validate(line: str) -> None:
    """Enforce the contest format: one non-empty line, at most 140 chars."""
    if not line or line != line.strip():
        raise ValueError("entry must be non-empty with no edge whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters; limit is {MAX_CHARS}")


def main() -> None:
    validate(LINE)

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
