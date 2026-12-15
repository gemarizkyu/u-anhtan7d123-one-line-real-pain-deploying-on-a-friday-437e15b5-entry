#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday.

Writes a single original one-liner (<=140 characters) to
/output/entry.txt, as the make.fun program/v1 harness expects.
Deterministic: no network, no randomness, no clock, no input.
"""

import os
from pathlib import Path

# 108 characters: the pocket-buzz coin flip after a 5 p.m. Friday deploy.
LINE = (
    "I deployed Friday at 5, so now every buzz in my pocket is either "
    "Mom checking in or production checking out."
)


def output_path() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be only whitespace"
    path = output_path()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
