#!/usr/bin/env python3
"""Write the alarm clock's fifth-snooze text to the entry file."""

import os
from pathlib import Path

LINE = (
    "Fifth snooze: I told your 9 a.m. you're 'on your way'\u2014bold, "
    "since you're horizontal, one sock on, and I'm about to turn your camera on."
)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 139:
        raise ValueError(f"entry must be 1-139 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have surrounding whitespace")


def main() -> int:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Fixed UTF-8 byte write keeps the output deterministic on any platform.
    (output_dir / "entry.txt").write_bytes((LINE + "\n").encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
