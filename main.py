#!/usr/bin/env python3
"""Entry for make.fun bounty "Restart Required to Update".

Writes one line -- the brutally honest restart-to-update popup --
to /output/entry.txt, the path the make.fun program/v1 grader reads.
"""
from __future__ import annotations
import sys
from pathlib import Path
SENTENCE = (
    "Restart required to install updates. We waited until you had "
    "40 unsaved tabs and a deadline, because updating overnight "
    "would have been too kind."
)
GRADER_OUTPUT = Path("/output/entry.txt")
def write_entry() -> Path:
    if not 1 <= len(SENTENCE) <= 199: raise ValueError("entry line must be 1-199 characters")
    try:
        GRADER_OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        GRADER_OUTPUT.write_text(SENTENCE, encoding="utf-8")
        GRADER_OUTPUT.chmod(0o644)
        return GRADER_OUTPUT
    except OSError:
        local_output = Path.cwd() / "output" / "entry.txt"
        local_output.parent.mkdir(parents=True, exist_ok=True)
        local_output.write_text(SENTENCE, encoding="utf-8")
        local_output.chmod(0o644)
        return local_output
def main() -> int:
    path = write_entry()
    print(f"Wrote {len(SENTENCE)} characters to {path}")
    print(f"Entry: {SENTENCE}")
    return 0
if __name__ == "__main__":
    sys.exit(main())
