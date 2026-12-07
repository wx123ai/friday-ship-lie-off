#!/usr/bin/env python3
"""The Friday Ship Lie-Off — make.fun entry.

Writes one lie you tell yourself before shipping on Friday to
/output/entry.txt. Python standard library only, no network, no
randomness, no clock: the same input always produces the same bytes.
"""

import os
import sys
from pathlib import Path

SENTENCE = (
    "It's fine \u2014 I'll just deploy Friday and fix it Monday."
)


def main() -> int:
    # Gate (RULES.txt): UTF-8 text, 1-140 characters, not whitespace-only.
    if not 1 <= len(SENTENCE) <= 140 or not SENTENCE.strip() or "\n" in SENTENCE:
        print("sentence must be 1-140 characters", file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(SENTENCE, encoding="utf-8")
    written = output_path.read_text(encoding="utf-8")
    if written != SENTENCE:
        print("output differs from sentence", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
