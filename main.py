#!/usr/bin/env python3
"""Funniest Cat Voicemail Greeting - make.fun entry.

Writes one voicemail greeting, as recorded by a cat, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Pure standard library; output is byte-identical on every run.
"""
import os
from pathlib import Path

# The greeting: 112 characters, within the 1-120 gate.
LINE = "You've reached the cat. I'm busy knocking things off the shelf. Leave a message \u2014 I'll pretend I never heard it."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
