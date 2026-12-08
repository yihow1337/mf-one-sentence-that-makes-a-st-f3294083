#!/usr/bin/env python3
"""make.fun entry: one sentence that makes a stranger smile.

Writes the sentence held in entry.txt (next to this file) to
entry.txt inside $MAKEFUN_OUTPUT_DIR (or /output). The output is a
byte-for-byte copy of the source, so every run produces identical bytes.
"""
import os
from pathlib import Path


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    # The sentence lives in entry.txt beside this file, so the text is edited
    # in one place and the program stays a thin, deterministic writer.
    src = Path(__file__).resolve().parent / "entry.txt"
    # Normalize to a single trailing newline so the output bytes never depend
    # on how the source happens to be saved; every run writes the same bytes.
    text = src.read_text(encoding="utf-8").rstrip("\n") + "\n"

    dest_dir = output_dir()
    dest_dir.mkdir(parents=True, exist_ok=True)
    (dest_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
